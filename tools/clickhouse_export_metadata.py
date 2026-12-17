#!/usr/bin/env python3
"""Export the live ClickHouse ``ashare`` structure snapshot to ``metadata.json``.

``schema/clickhouse/metadata.json`` is the live table/column snapshot consumed by
``tools/gen_semantic_layer.py`` (types + row counts + watermarks + column comments).
Unlike the DDL snapshots (``clickhouse_export_ddl.py``), this captures runtime
facts that ``SHOW CREATE TABLE`` cannot give: ``total_rows``, per-table date
watermarks, and the column COMMENT contract.

Source of truth merge:
  - structure / types / row counts / watermarks  <- live ``system.tables`` /
    ``system.columns`` + per-table ``min/max(date_column)``
  - column comments                              <- ``schema/clickhouse/comments.yaml``
    (the reviewed unit/caliber contract) overrides the live ``system.columns.comment``
    so the generated docs always carry the authoritative units even before
    ``COMMENT COLUMN`` is applied to every new table.

The per-table watermark date column comes from ``--date-columns`` (a JSON
``{table: column|null}`` map) or, failing that, the catalog entry's ``date_column``.
Tables with a null date column (snapshot / month / quarter grain) carry no watermark.

Credentials are read from the environment (``CLICKHOUSE_HOST`` / ``CLICKHOUSE_PORT``
/ ``CLICKHOUSE_USER`` / ``CLICKHOUSE_PASSWORD`` / ``CLICKHOUSE_DATABASE``) or an
``--env`` dotenv file (default ``/opt/qdata/.env`` on the production host). No
credential value is ever written to the output. Run on the host or inside the VPC;
the public endpoint is IP-whitelisted.

Usage::

    python tools/clickhouse_export_metadata.py \
        --date-columns /tmp/date_column_map_139.json \
        --comments schema/clickhouse/comments.yaml \
        --out schema/clickhouse/metadata.json --asof 2026-12-16
"""

from __future__ import annotations

import argparse
import json
import os
import re
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any

_CONNECTION_KEYS = (
    "CLICKHOUSE_HOST",
    "CLICKHOUSE_PORT",
    "CLICKHOUSE_DATABASE",
    "CLICKHOUSE_USER",
    "CLICKHOUSE_PASSWORD",
)
_ISO_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
_COMPACT_RE = re.compile(r"^\d{8}$")
_DEFAULT_ENV_PATH = "/opt/qdata/.env"


def load_env(path: str | None) -> dict[str, str]:
    """Read ClickHouse connection keys from a dotenv file, env vars winning.

    Args:
        path: dotenv file path, or None to read only the process environment.

    Returns:
        Mapping of the five ``CLICKHOUSE_*`` connection keys (plus any other
        dotenv entries) with quotes stripped; env vars override file values.
    """
    values: dict[str, str] = {}
    if path and os.path.exists(path):
        for line in Path(path).read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, _, raw = line.partition("=")
            values[key.strip()] = raw.strip().strip('"').strip("'")
    for key in _CONNECTION_KEYS:
        if os.environ.get(key):
            values[key] = os.environ[key]
    return values


class ClickHouseHTTP:
    """Minimal read-only HTTP client (JSONEachRow), no third-party deps."""

    def __init__(self, env: dict[str, str]) -> None:
        host = env.get("CLICKHOUSE_HOST", "127.0.0.1")
        port = env.get("CLICKHOUSE_PORT", "8123")
        self.database = env.get("CLICKHOUSE_DATABASE", "ashare")
        params = {
            "database": self.database,
            "max_threads": "2",
            "max_memory_usage": "500000000",
        }
        self.url = f"http://{host}:{port}/?" + urllib.parse.urlencode(params)
        self.headers = {
            "X-ClickHouse-User": env.get("CLICKHOUSE_USER", "default"),
            "X-ClickHouse-Key": env.get("CLICKHOUSE_PASSWORD", ""),
        }

    def query(self, sql: str, timeout: int = 120) -> list[dict[str, Any]]:
        request = urllib.request.Request(
            self.url, data=sql.encode("utf-8"), headers=self.headers, method="POST"
        )
        try:
            with urllib.request.urlopen(
                request, timeout=timeout
            ) as response:  # noqa: S310
                body = response.read().decode("utf-8", "replace")
        except urllib.error.HTTPError as exc:
            detail = exc.read().decode("utf-8", "replace")[:400]
            raise RuntimeError(f"ClickHouse HTTP {exc.code}: {detail}") from exc
        except urllib.error.URLError as exc:
            raise RuntimeError(f"ClickHouse unreachable: {exc}") from exc
        return [json.loads(line) for line in body.splitlines() if line.strip()]


def normalize_date(value: Any) -> str | None:
    """Normalize a ClickHouse date value (Date or YYYYMMDD String) to ISO."""
    if value is None:
        return None
    text = str(value).strip()
    if not text or text in ("0", "0000-00-00"):
        return None
    if _ISO_RE.match(text):
        return text
    if _COMPACT_RE.match(text):
        return f"{text[0:4]}-{text[4:6]}-{text[6:8]}"
    return None


def load_comments(path: Path | None) -> dict[str, dict[str, str]]:
    """Load the comments.yaml column-comment contract, failing soft to empty.

    Args:
        path: comments.yaml path, or None / missing file to yield no contract.

    Returns:
        Nested ``{table: {column: comment}}`` mapping; empty when unavailable.
    """
    if path is None or not path.is_file():
        return {}
    import yaml

    doc = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    out: dict[str, dict[str, str]] = {}
    for table, tdef in (doc.get("tables") or {}).items():
        cols = (tdef or {}).get("columns") or {}
        out[str(table)] = {str(c): str(v) for c, v in cols.items() if v is not None}
    return out


def load_date_columns(
    map_path: Path | None, catalog_path: Path | None
) -> dict[str, str | None]:
    """Resolve the per-table watermark date column from a map or the catalog.

    Args:
        map_path: explicit ``{table: column|null}`` JSON map (preferred).
        catalog_path: catalog.yaml fallback, reading each entry's date_column.

    Returns:
        ``{table: date_column|null}``; empty when neither source is available.
    """
    if map_path is not None and map_path.is_file():
        return json.loads(map_path.read_text(encoding="utf-8"))
    if catalog_path is not None and catalog_path.is_file():
        import yaml

        doc = yaml.safe_load(catalog_path.read_text(encoding="utf-8")) or {}
        return {
            str(name): (entry or {}).get("date_column")
            for name, entry in (doc.get("tables") or {}).items()
        }
    return {}


def export(
    client: ClickHouseHTTP,
    date_columns: dict[str, str | None],
    comments: dict[str, dict[str, str]],
    asof: str,
) -> dict[str, Any]:
    """Export the live ashare structure snapshot in gen_semantic_layer format.

    Args:
        client: connected read-only ClickHouse HTTP client.
        date_columns: per-table watermark column (null skips the watermark).
        comments: comments.yaml contract overriding live column comments.
        asof: ``exported_at`` label (YYYY-MM-DD).

    Returns:
        ``{database, exported_at, table_count, tables[]}`` where each table
        carries engine/keys/total_rows/columns/min_date/max_date/date_column.
    """
    db = client.database
    tables_meta = client.query(
        "SELECT name, engine, partition_key, sorting_key, comment, total_rows "
        f"FROM system.tables WHERE database = '{db}' ORDER BY name FORMAT JSONEachRow"
    )
    columns_rows = client.query(
        "SELECT table, position, name, type, comment, default_kind "
        f"FROM system.columns WHERE database = '{db}' "
        "ORDER BY table, position FORMAT JSONEachRow"
    )
    by_table: dict[str, list[dict[str, Any]]] = {}
    for row in columns_rows:
        by_table.setdefault(row["table"], []).append(row)

    tables: list[dict[str, Any]] = []
    for tm in tables_meta:
        name = tm["name"]
        cols = []
        contract = comments.get(name, {})
        for cr in by_table.get(name, []):
            comment = contract.get(cr["name"]) or cr.get("comment") or ""
            cols.append(
                {
                    "position": cr["position"],
                    "name": cr["name"],
                    "type": cr["type"],
                    "comment": comment,
                    "default_kind": cr.get("default_kind") or "",
                }
            )
        date_col = date_columns.get(name)
        date_type = None
        min_date = max_date = None
        if date_col:
            date_type = next((c["type"] for c in cols if c["name"] == date_col), None)
            if date_type:
                wm = client.query(
                    f"SELECT min(`{date_col}`) AS mn, max(`{date_col}`) AS mx "
                    f"FROM {db}.`{name}` FORMAT JSONEachRow",
                    timeout=300,
                )
                if wm:
                    min_date = normalize_date(wm[0].get("mn"))
                    max_date = normalize_date(wm[0].get("mx"))
        tables.append(
            {
                "name": name,
                "engine": tm.get("engine") or "",
                "partition_key": tm.get("partition_key") or "",
                "sorting_key": tm.get("sorting_key") or "",
                "comment": tm.get("comment") or "",
                "total_rows": int(tm.get("total_rows") or 0),
                "columns": cols,
                "min_date": min_date,
                "max_date": max_date,
                "date_column": date_col,
                "date_type": date_type,
            }
        )
    return {
        "database": db,
        "exported_at": asof,
        "table_count": len(tables),
        "tables": tables,
    }


def main() -> int:
    """CLI entry: export metadata.json from the live database; returns exit code."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--env", default=_DEFAULT_ENV_PATH)
    parser.add_argument("--date-columns", type=Path, default=None)
    parser.add_argument("--catalog", type=Path, default=None)
    parser.add_argument("--comments", type=Path, default=None)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--asof", default=None, help="exported_at label (YYYY-MM-DD)")
    args = parser.parse_args()

    from datetime import date

    asof = args.asof or date.today().isoformat()
    client = ClickHouseHTTP(load_env(args.env))
    date_columns = load_date_columns(args.date_columns, args.catalog)
    comments = load_comments(args.comments)
    doc = export(client, date_columns, comments, asof)
    args.out.write_text(
        json.dumps(doc, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"
    )
    total_cols = sum(len(t["columns"]) for t in doc["tables"])
    commented = sum(1 for t in doc["tables"] for c in t["columns"] if c["comment"])
    total_rows = sum(t["total_rows"] for t in doc["tables"])
    print(
        f"exported {doc['table_count']} tables / {total_cols} columns "
        f"(commented {commented}) / {total_rows:,} rows -> {args.out}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
