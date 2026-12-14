"""Deliver an HTML report to the user through the Resource Manager (RM).

Flow (RM private-OSS egress contract):
  1. POST /api/v1/agent/report-upload-credential with the per-box agent
      token -> RM books a report row and returns a short-lived STS triple
      scoped to PutObject on the caller's own prefix, plus the internal
      OSS endpoint, bucket and preallocated object key. The request carries
      an optional ``title`` (from the HTML <title>, <=200 characters) so the
      user's report list shows a human-readable name; absent/blank keeps the
      report id as the title (old RM ignores the body entirely).
  2. PUT the HTML bytes to OSS through the internal endpoint with
     oss2.StsAuth (the sandbox VPC reaches the internal endpoint; the
     public endpoint is not usable for uploads).
  3. POST /api/v1/agent/report-uploaded {report_id, sha256, size} -> RM
     HEAD-verifies the object and flips the report row to ready.

The owner then views or shares the report from the RM web report list;
there is no sandbox-local URL. The success receipt prints a clickable
``report_url`` under the public RM base so the agent can hand the user a
link. Credentials (agent token, STS triple) are read once, held in memory
only, and never printed or persisted.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
import urllib.error
import urllib.request
from html import unescape
from pathlib import Path
from typing import Any

import oss2

# Preset in the sandbox by the RM provisioning template.
DEFAULT_TOKEN_FILE = Path("/home/opencode/.config/rm/agent-token")
RM_URL_ENV = "RM_AGENT_API_URL"
HTTP_TIMEOUT_S = 30

# Public RM web base used to shape the clickable report link in the receipt.
DEFAULT_PUBLIC_BASE = "https://www.jetwind.net/sandbox"

# Upload headers required by the egress contract: inline HTML rendering,
# no CDN caching of the privately served object.
UPLOAD_HEADERS = {
    "Content-Type": "text/html; charset=utf-8",
    "Cache-Control": "private, no-store",
    "Content-Disposition": "inline",
}

# The report renders under CSP "sandbox allow-scripts" on an opaque origin:
# any external fetch (CDN script, stylesheet, font, image) is dead weight or
# blocked outright, so the HTML must carry everything inline.
_EXTERNAL_SCRIPT_RE = re.compile(r"<script\b[^>]*\bsrc\s*=", re.IGNORECASE)
_EXTERNAL_LINK_RE = re.compile(r"<link\b[^>]*\bhref\s*=\s*[\"']?https?://", re.IGNORECASE)
_EXTERNAL_CSS_URL_RE = re.compile(r"url\(\s*[\"']?https?://", re.IGNORECASE)

# VT-STRAT-0018 R3: "HTML exists but charts are blank" must not reach the user.
# Chart presence: the adaptive engine renders hosts with data-chart-host; the
# fixed templates call echarts.init directly. When either appears, one inline
# script must carry the ECharts runtime marker at bundle scale. Presence+size
# is NOT integrity: the build/startup sha256 gate (check_vendor_integrity.py)
# owns bundle integrity; this gate only proves the runtime was actually
# inlined. The threshold is tied to the full UMD build pinned in the engine's
# vendor/manifest.json (~1.1MB); a future tree-shaken build below it would
# need this threshold revisited.
_CHART_PRESENCE_RE = re.compile(r"data-chart-host|echarts\.init\(", re.IGNORECASE)
_INLINE_SCRIPT_RE = re.compile(r"<script\b([^>]*)>([\s\S]*?)</script>", re.IGNORECASE)
_SCRIPT_SRC_RE = re.compile(r"\bsrc\s*=", re.IGNORECASE)
_ECHARTS_RUNTIME_MARKER = "_echarts_instance_"
_MIN_RUNTIME_BYTES = 100 * 1024

# R4: report title for the RM list. RM validates max_length=200 in code points
# (Pydantic str), trims, and falls back to report_id when absent/blank.
_TITLE_RE = re.compile(r"<title\b[^>]*>([\s\S]*?)</title>", re.IGNORECASE)
MAX_TITLE_CHARS = 200


def assert_self_contained(html: str) -> None:
    """Reject HTML that would need external fetches to render.

    Raises:
        ValueError: Naming the first external reference found.
    """
    for pattern, what in (
        (_EXTERNAL_SCRIPT_RE, "external <script src> (inline the JS instead)"),
        (_EXTERNAL_LINK_RE, "external <link href> (inline the CSS instead)"),
        (_EXTERNAL_CSS_URL_RE, "external CSS url() (use system fonts / inline assets)"),
    ):
        match = pattern.search(html)
        if match:
            raise ValueError(f"report HTML is not self-contained: {what}")


def assert_runtime_present(html: str) -> None:
    """Reject chart-bearing HTML whose ECharts runtime was not inlined.

    Tables-only reports (no chart markers) pass untouched. Prose/code samples
    mentioning the markers also pass in practice because both renderers inline
    the full bundle unconditionally.

    Raises:
        ValueError: When chart containers/init calls exist but no inline
            script carries the ECharts runtime marker at >= 100KB.
    """
    if not _CHART_PRESENCE_RE.search(html):
        return
    for match in _INLINE_SCRIPT_RE.finditer(html):
        attrs, body = match.group(1), match.group(2)
        if _SCRIPT_SRC_RE.search(attrs):
            continue
        if _ECHARTS_RUNTIME_MARKER in body and len(body.encode("utf-8")) >= _MIN_RUNTIME_BYTES:
            return
    raise ValueError(
        "report HTML has chart containers but no inline ECharts runtime "
        f"(marker {_ECHARTS_RUNTIME_MARKER!r} in a script block >= {_MIN_RUNTIME_BYTES} bytes); "
        "charts would render blank — re-render with an intact vendor bundle"
    )


def extract_title(html: str) -> str:
    """First <title>, unescaped, whitespace-collapsed, capped at 200 chars.

    Returns "" when absent or blank so the credential body stays empty and
    RM defaults the title to report_id.
    """
    match = _TITLE_RE.search(html)
    if not match:
        return ""
    return " ".join(unescape(match.group(1)).split())[:MAX_TITLE_CHARS]


def read_agent_token(token_file: Path) -> str:
    """Read the per-box agent token; never log or echo it."""
    token = token_file.read_text(encoding="utf-8").strip()
    if not token:
        raise ValueError(f"agent token file is empty: {token_file}")
    return token


def _post_json(url: str, token: str, payload: dict | None = None) -> dict[str, Any]:
    """POST to an RM agent endpoint and return its JSON response.

    Error bodies from RM carry only a safe ``detail`` string; anything
    else is reduced to the HTTP status so no response content can leak.
    """
    data = json.dumps(payload).encode("utf-8") if payload is not None else b""
    request = urllib.request.Request(
        url,
        data=data,
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=HTTP_TIMEOUT_S) as response:
            return json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        detail = ""
        try:
            detail = str(json.loads(exc.read().decode("utf-8")).get("detail", ""))
        except (ValueError, UnicodeDecodeError):
            pass
        raise RuntimeError(f"RM answered HTTP {exc.code}: {detail}".rstrip(": ")) from exc
    except urllib.error.URLError as exc:
        raise RuntimeError(f"RM unreachable at {url}: {exc.reason}") from exc


def put_report_html(credential: dict[str, Any], payload: bytes) -> None:
    """PUT the report bytes to OSS via the internal endpoint using STS."""
    auth = oss2.StsAuth(
        credential["access_key_id"],
        credential["access_key_secret"],
        credential["security_token"],
    )
    bucket = oss2.Bucket(auth, "https://" + credential["endpoint"], credential["bucket"])
    try:
        bucket.put_object(credential["object_key"], payload, headers=UPLOAD_HEADERS)
    except oss2.exceptions.OssError as exc:
        # str(OssError) can echo the access key id; surface only safe fields.
        raise RuntimeError(
            f"OSS upload failed: status={exc.status} code={exc.code} "
            f"request_id={exc.request_id}"
        ) from exc


def upload_report(html_path: Path, rm_url: str, token_file: Path) -> dict[str, Any]:
    """Run the full credential -> PUT -> confirm flow for one HTML file.

    Returns:
        The RM confirmation document {report_id, status, size_bytes}.

    Raises:
        FileNotFoundError: If html_path does not exist.
        ValueError: If the HTML is not self-contained, carries chart containers
            without an inline ECharts runtime, or the token is empty.
        RuntimeError: On RM or OSS failure (message carries no credentials).
    """
    payload = html_path.read_bytes()
    try:
        html_text = payload.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise ValueError(f"report HTML must be UTF-8: {html_path}") from exc
    assert_self_contained(html_text)
    assert_runtime_present(html_text)

    token = read_agent_token(token_file)
    base = rm_url.rstrip("/")
    title = extract_title(html_text)
    credential = _post_json(
        f"{base}/api/v1/agent/report-upload-credential",
        token,
        {"title": title} if title else None,
    )
    put_report_html(credential, payload)
    return _post_json(
        f"{base}/api/v1/agent/report-uploaded",
        token,
        {
            "report_id": credential["report_id"],
            "sha256": hashlib.sha256(payload).hexdigest(),
            "size": len(payload),
        },
    )


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Upload an HTML report to the user via the Resource Manager."
    )
    parser.add_argument("html_path", help="Path to the self-contained HTML file")
    parser.add_argument(
        "--rm-url",
        default="",
        help=f"RM base URL (default: ${RM_URL_ENV} preset in the sandbox)",
    )
    parser.add_argument(
        "--token-file",
        default=str(DEFAULT_TOKEN_FILE),
        help=f"Per-box agent token file (default: {DEFAULT_TOKEN_FILE})",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Validate the HTML and print the upload plan without any network call",
    )
    parser.add_argument(
        "--public-base",
        default=DEFAULT_PUBLIC_BASE,
        help=f"Public RM web base for the report link (default: {DEFAULT_PUBLIC_BASE})",
    )
    args = parser.parse_args()

    html_path = Path(args.html_path)
    try:
        if args.dry_run:
            payload = html_path.read_bytes()
            html_text = payload.decode("utf-8")
            assert_self_contained(html_text)
            assert_runtime_present(html_text)
            print(f"[DRY RUN] {html_path}: {len(payload)} bytes, self-contained OK, runtime presence OK")
            title = extract_title(html_text)
            credential_plan = f" {{title: {title!r}}}" if title else " (no title)"
            print("[DRY RUN] POST /api/v1/agent/report-upload-credential" + credential_plan)
            print("[DRY RUN] oss2 PUT via internal endpoint (STS, PutObject-only)")
            print("[DRY RUN] POST /api/v1/agent/report-uploaded {report_id, sha256, size}")
            return
        rm_url = args.rm_url or os.environ.get(RM_URL_ENV, "")
        if not rm_url:
            raise ValueError(f"RM base URL missing: pass --rm-url or set ${RM_URL_ENV}")
        result = upload_report(html_path, rm_url, Path(args.token_file))
        print(
            f"Uploaded report {result['report_id']} "
            f"(status={result['status']}, {result['size_bytes']} bytes). "
            "The owner can view or share it from the RM report list."
        )
        print(
            f"report_url: {args.public_base.rstrip('/')}/reports/{result['report_id']}"
        )
    except (FileNotFoundError, ValueError, RuntimeError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
