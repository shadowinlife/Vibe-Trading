"""ECharts vendor integrity gate (VT-STRAT-0018 R2).

The adaptive engine's vendor bundle used to be a git symlink to the html-report
asset. Checkout environments with ``core.symlinks=false`` flattened it into a
55-byte path-text file, the renderer inlined that text as "JavaScript", and
every adaptive report shipped with blank charts. The fix materializes both
copies as real files and reconciles them against ``vendor/manifest.json`` at
build time (build.sh + Dockerfile RUN) and startup (entrypoint ``--repair``).

These tests cover the gate logic on synthetic trees, the real shipped tree as
a positive control, and the wiring that puts the gate on every path an image
can take. All offline; no Docker build required.
"""

from __future__ import annotations

import hashlib
import importlib.util
import json
from pathlib import Path

import pytest

OPENCODE_AGENT_DIR = Path(__file__).resolve().parents[1]
SKILLS_ROOT = OPENCODE_AGENT_DIR / "skills"
GATE_SCRIPT = OPENCODE_AGENT_DIR / "scripts" / "check_vendor_integrity.py"
ENGINE_VENDOR = SKILLS_ROOT / "generate-interactive-business-report" / "vendor"
SHARED_ASSET = SKILLS_ROOT / "html-report" / "scripts" / "reports" / "assets" / "echarts.min.js"

_spec = importlib.util.spec_from_file_location("check_vendor_integrity", GATE_SCRIPT)
gate = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(gate)

# Synthetic bundle: big enough to exercise the >=100KB corrupt-copy case without
# carrying a real 1.1MB fixture. The gate reconciles sha256+bytes, not semantics.
FAKE_BUNDLE = b"/* synthetic echarts runtime for gate tests */\n" + b"x" * (120 * 1024)
FAKE_SHA = hashlib.sha256(FAKE_BUNDLE).hexdigest()
POINTER_TEXT = "../../html-report/scripts/reports/assets/echarts.min.js"


@pytest.fixture
def fake_tree(tmp_path: Path) -> Path:
    """A minimal skills root with two byte-identical bundle copies + manifest."""
    vendor = tmp_path / "generate-interactive-business-report" / "vendor"
    vendor.mkdir(parents=True)
    asset = tmp_path / "html-report" / "scripts" / "reports" / "assets" / "echarts.min.js"
    asset.parent.mkdir(parents=True)
    (vendor / "echarts.custom.min.js").write_bytes(FAKE_BUNDLE)
    asset.write_bytes(FAKE_BUNDLE)
    (vendor / "manifest.json").write_text(
        json.dumps(
            {
                "bundle": "echarts.custom.min.js",
                "shared_with": "../../html-report/scripts/reports/assets/echarts.min.js",
                "bytes": len(FAKE_BUNDLE),
                "sha256": FAKE_SHA,
            }
        ),
        encoding="utf-8",
    )
    return tmp_path


class TestGateLogic:
    def test_good_tree_passes(self, fake_tree: Path, capsys):
        assert gate.check(fake_tree, repair=False) == 0
        assert "OK" in capsys.readouterr().out

    def test_flattened_vendor_fails_fast(self, fake_tree: Path, capsys):
        """The incident shape: symlink flattened to path text at checkout."""
        vendor_file = fake_tree / "generate-interactive-business-report" / "vendor" / "echarts.custom.min.js"
        vendor_file.write_text(POINTER_TEXT, encoding="utf-8")
        assert gate.check(fake_tree, repair=False) == 1
        assert "echarts.custom.min.js" in capsys.readouterr().err

    def test_flattened_vendor_repair_restores_from_sibling(self, fake_tree: Path, capsys):
        vendor_file = fake_tree / "generate-interactive-business-report" / "vendor" / "echarts.custom.min.js"
        vendor_file.write_text(POINTER_TEXT, encoding="utf-8")
        assert gate.check(fake_tree, repair=True) == 0
        assert vendor_file.read_bytes() == FAKE_BUNDLE
        assert "VENDOR REPAIR FIRED" in capsys.readouterr().out

    def test_both_copies_bad_fails_even_with_repair(self, fake_tree: Path, capsys):
        vendor_file = fake_tree / "generate-interactive-business-report" / "vendor" / "echarts.custom.min.js"
        asset = fake_tree / "html-report" / "scripts" / "reports" / "assets" / "echarts.min.js"
        vendor_file.write_text(POINTER_TEXT, encoding="utf-8")
        asset.write_text(POINTER_TEXT, encoding="utf-8")
        assert gate.check(fake_tree, repair=True) == 1
        assert "both copies" in capsys.readouterr().err

    def test_large_but_corrupt_bundle_fails(self, fake_tree: Path):
        """>=100KB is not integrity: a truncated/corrupt big bundle must fail.

        This is the R3 upload gate's blind spot (presence+size, not integrity);
        the sha256 gate is the layer that catches it.
        """
        vendor_file = fake_tree / "generate-interactive-business-report" / "vendor" / "echarts.custom.min.js"
        vendor_file.write_bytes(FAKE_BUNDLE[:-1])  # one byte short, still >100KB
        assert gate.check(fake_tree, repair=False) == 1

    def test_shared_copy_drift_fails_and_repairs(self, fake_tree: Path, capsys):
        asset = fake_tree / "html-report" / "scripts" / "reports" / "assets" / "echarts.min.js"
        asset.write_bytes(b"drifted")
        assert gate.check(fake_tree, repair=False) == 1
        assert gate.check(fake_tree, repair=True) == 0
        assert asset.read_bytes() == FAKE_BUNDLE
        assert "VENDOR REPAIR FIRED" in capsys.readouterr().out

    def test_missing_manifest_fails(self, fake_tree: Path):
        (fake_tree / "generate-interactive-business-report" / "vendor" / "manifest.json").unlink()
        assert gate.check(fake_tree, repair=False) == 1

    def test_repair_write_failure_is_fatal(self, fake_tree: Path, monkeypatch, capsys):
        """A read-only skills root must not silently pass after a failed repair."""
        vendor_file = fake_tree / "generate-interactive-business-report" / "vendor" / "echarts.custom.min.js"
        vendor_file.write_text(POINTER_TEXT, encoding="utf-8")

        def refuse(*args, **kwargs):
            raise OSError("read-only file system")

        monkeypatch.setattr(gate.shutil, "copyfile", refuse)
        assert gate.check(fake_tree, repair=True) == 1
        assert "repair" in capsys.readouterr().err.lower()


class TestShippedTree:
    """Positive control on the real skills tree the image actually ships."""

    def test_real_tree_passes_gate(self):
        assert gate.check(SKILLS_ROOT, repair=False) == 0

    def test_both_copies_are_byte_identical(self):
        vendor_file = ENGINE_VENDOR / "echarts.custom.min.js"
        assert vendor_file.read_bytes() == SHARED_ASSET.read_bytes()

    def test_vendor_copy_is_a_real_file_not_a_symlink(self):
        """Materialized in git (VT-STRAT-0018): no checkout environment can flatten it."""
        vendor_file = ENGINE_VENDOR / "echarts.custom.min.js"
        assert not vendor_file.is_symlink()
        assert vendor_file.stat().st_size > 1_000_000

    def test_manifest_matches_shipped_bytes(self):
        manifest = json.loads((ENGINE_VENDOR / "manifest.json").read_text(encoding="utf-8"))
        data = SHARED_ASSET.read_bytes()
        assert len(data) == manifest["bytes"]
        assert hashlib.sha256(data).hexdigest() == manifest["sha256"]


class TestWiring:
    """The gate must sit on every path an image can take (structural pins)."""

    def test_gitattributes_marks_bundles_binary(self):
        attributes = (OPENCODE_AGENT_DIR.parent / ".gitattributes").read_text(encoding="utf-8")
        assert (
            "OpencodeAgent/skills/generate-interactive-business-report/vendor/echarts.custom.min.js -text" in attributes
        )
        assert "OpencodeAgent/skills/html-report/scripts/reports/assets/echarts.min.js -text" in attributes

    def test_dockerfile_copies_gate_and_runs_it_after_skills(self):
        dockerfile = (OPENCODE_AGENT_DIR / "Dockerfile").read_text(encoding="utf-8")
        copy_skills = dockerfile.index("COPY --chown=opencode:opencode skills/")
        copy_gate = dockerfile.index("COPY scripts/check_vendor_integrity.py")
        run_gate = dockerfile.index("RUN /opt/venv/bin/python3 /opt/opencode-config/check_vendor_integrity.py")
        assert copy_skills < copy_gate < run_gate

    def test_build_sh_checks_source_tree_before_docker_build(self):
        build_sh = (OPENCODE_AGENT_DIR / "build.sh").read_text(encoding="utf-8")
        gate_call = build_sh.index("check_vendor_integrity.py")
        app_build = build_sh.index("=== Building app image")
        assert gate_call < app_build

    def test_entrypoint_gates_startup_with_repair_and_fatal(self):
        entrypoint = (OPENCODE_AGENT_DIR / "entrypoint.sh").read_text(encoding="utf-8")
        assert "check_vendor_integrity.py" in entrypoint
        assert "--repair" in entrypoint
        gate_call = entrypoint.index("check_vendor_integrity.py")
        serve = entrypoint.index("opencode serve --port 4096")
        assert gate_call < serve, "vendor gate must run before opencode serves"

    def test_readiness_check_verifies_vendor_and_rejects_repair_marker(self):
        readiness = (OPENCODE_AGENT_DIR / "scripts" / "check_startup_readiness.sh").read_text(encoding="utf-8")
        assert "check_vendor_integrity.py" in readiness
        assert "VENDOR REPAIR FIRED" in readiness
