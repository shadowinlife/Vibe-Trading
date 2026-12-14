#!/usr/bin/env python3
"""Reconcile the shared ECharts bundle copies against vendor/manifest.json.

The adaptive engine (generate-interactive-business-report) and html-report
inline one shared ECharts bundle. The engine's vendor copy used to be a git
symlink to the html-report asset; checkout environments with
``core.symlinks=false`` flattened it into a path-text file, the renderer
inlined that text as "JavaScript", and adaptive reports shipped with blank
charts (VT-STRAT-0018). Both copies are now real files, reconciled against
the single manifest source of truth at three points:

  - build.sh, before docker build (the source tree / build context);
  - Dockerfile RUN, right after COPY skills/ (image content, authoritative);
  - entrypoint.sh at startup with --repair (self-heal an invalid copy from the
    manifest-valid sibling). A repair firing means the build gate was bypassed
    or the tree was tampered with, so scripts/check_startup_readiness.sh
    treats the VENDOR REPAIR FIRED marker as a release failure.

stdlib only. Exit 0 = both copies match the manifest; exit 1 = mismatch.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import shutil
import sys
from pathlib import Path

ENGINE_DIR = "generate-interactive-business-report"


def _digest(path: Path) -> tuple[int, str] | None:
    try:
        data = path.read_bytes()
    except OSError:
        return None
    return len(data), hashlib.sha256(data).hexdigest()


def _matches(path: Path, expected_bytes: int, expected_sha: str) -> bool:
    return _digest(path) == (expected_bytes, expected_sha)


def check(skills_root: Path, repair: bool) -> int:
    """Reconcile both bundle copies against the manifest.

    Args:
        skills_root: Directory holding generate-interactive-business-report/
            and html-report/.
        repair: When True, restore an invalid copy from the manifest-valid
            sibling (entrypoint self-heal); a repair prints VENDOR REPAIR
            FIRED so the release readiness check can fail on it.

    Returns:
        0 when both copies match sha256+bytes, 1 otherwise.
    """
    vendor_dir = skills_root / ENGINE_DIR / "vendor"
    try:
        manifest = json.loads((vendor_dir / "manifest.json").read_text(encoding="utf-8"))
        expected_sha = str(manifest["sha256"])
        expected_bytes = int(manifest["bytes"])
        bundle_path = vendor_dir / str(manifest["bundle"])
        shared_path = (vendor_dir / str(manifest["shared_with"])).resolve()
    except (OSError, ValueError, KeyError) as exc:
        print(f"vendor integrity: cannot read manifest under {vendor_dir}: {exc}", file=sys.stderr)
        return 1

    bundle_ok = _matches(bundle_path, expected_bytes, expected_sha)
    shared_ok = _matches(shared_path, expected_bytes, expected_sha)
    if bundle_ok and shared_ok:
        print(f"vendor integrity OK: sha256 {expected_sha[:12]}… ({expected_bytes} bytes, both copies)")
        return 0

    if not repair:
        bad = [str(p) for p, ok in ((bundle_path, bundle_ok), (shared_path, shared_ok)) if not ok]
        print(
            "vendor integrity: sha256/bytes mismatch vs manifest.json "
            f"(expected {expected_sha[:12]}…, {expected_bytes} bytes); bad copies: {', '.join(bad)}",
            file=sys.stderr,
        )
        return 1

    if not bundle_ok and not shared_ok:
        print(
            "vendor integrity: both copies invalid; cannot repair "
            f"(expected sha256 {expected_sha[:12]}…, {expected_bytes} bytes)",
            file=sys.stderr,
        )
        return 1

    source, target = (shared_path, bundle_path) if shared_ok else (bundle_path, shared_path)
    try:
        tmp = target.with_name(target.name + ".repair-tmp")
        shutil.copyfile(source, tmp)
        os.replace(tmp, target)  # replaces a flattened file or symlink atomically
    except OSError as exc:
        print(f"vendor integrity: repair write failed for {target}: {exc}", file=sys.stderr)
        return 1
    if not _matches(target, expected_bytes, expected_sha):
        print(f"vendor integrity: repair did not produce a matching copy at {target}", file=sys.stderr)
        return 1
    print(f"VENDOR REPAIR FIRED: {target} restored from {source} (sha256 {expected_sha[:12]}…)")
    return 0


def main() -> None:
    parser = argparse.ArgumentParser(description="Reconcile ECharts bundle copies against vendor/manifest.json.")
    parser.add_argument(
        "--skills-root",
        type=Path,
        default=None,
        help="skills root holding generate-interactive-business-report/ and html-report/ "
        "(default: OpencodeAgent/skills next to this script's repo checkout)",
    )
    parser.add_argument(
        "--repair",
        action="store_true",
        help="restore an invalid copy from the manifest-valid sibling (entrypoint self-heal)",
    )
    args = parser.parse_args()
    skills_root = args.skills_root or Path(__file__).resolve().parent.parent / "skills"
    sys.exit(check(skills_root, args.repair))


if __name__ == "__main__":
    main()
