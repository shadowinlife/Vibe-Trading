"""Integration of the vendored adaptive report engine with the delivery gate.

The engine runs through its real CLI: rendered output must pass the upload
boundary's self-contained check, the A-share theme must carry red-up semantics
and CJK fonts, and malformed specifications must fail validation.

VT-STRAT-0018 R2: the vendor ECharts copy is a materialized real file; a
flattened-symlink checkout (path text) must self-heal through the manifest's
shared_with at render time, and fail loud when both copies are pointers.
"""

from __future__ import annotations

import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

from scripts.reports import upload_report

ENGINE_DIR = Path(__file__).resolve().parents[2] / "generate-interactive-business-report"
RENDERER = ENGINE_DIR / "scripts" / "render_html_report.py"
ASHARE_THEME = ENGINE_DIR / "theme.ashare.json"
RENDER_TIMEOUT_S = 60
SHARED_ASSET = ENGINE_DIR.parent / "html-report" / "scripts" / "reports" / "assets" / "echarts.min.js"
POINTER_TEXT = "../../html-report/scripts/reports/assets/echarts.min.js"

sys.path.insert(0, str(ENGINE_DIR / "scripts"))
import render_html_report as engine_renderer  # noqa: E402  (path set above)


def _minimal_spec() -> dict:
    return {
        "meta": {
            "title": "科创板 ETF 动量策略周报",
            "scope": "588000.SH 单标的动量信号",
            "source": "策略回测摘要（测试夹具）",
        },
        "sections": [
            {
                "id": "signal",
                "title": "本周信号",
                "blocks": [
                    {
                        "type": "paragraph",
                        "text": "MA10 上穿 MA30，动量评分 3.2，触发买入信号。",
                    },
                    {"type": "list", "items": ["收盘价 1.052 元", "RSI(14) = 58.3"]},
                ],
            }
        ],
    }


def _render(spec: dict, out_path: Path, *extra: str) -> subprocess.CompletedProcess:
    spec_path = out_path.with_suffix(".spec.json")
    spec_path.write_text(json.dumps(spec, ensure_ascii=False), encoding="utf-8")
    return subprocess.run(
        [sys.executable, "-B", str(RENDERER), str(spec_path), str(out_path), *extra],
        capture_output=True,
        text=True,
        timeout=RENDER_TIMEOUT_S,
        check=False,
    )


def test_minimal_spec_render_passes_delivery_self_containment_gate(tmp_path):
    out = tmp_path / "report.html"
    result = _render(_minimal_spec(), out)
    assert result.returncode == 0, result.stderr
    upload_report.assert_self_contained(out.read_text(encoding="utf-8"))


def test_ashare_theme_render_carries_red_up_and_cjk_fonts(tmp_path):
    out = tmp_path / "report.html"
    result = _render(_minimal_spec(), out, "--theme", str(ASHARE_THEME))
    assert result.returncode == 0, result.stderr
    html = out.read_text(encoding="utf-8")
    assert "#e11d48" in html.lower(), "red-up positive color missing"
    assert "Noto Sans SC" in html, "CJK font stack missing"


def test_check_rejects_section_missing_required_blocks(tmp_path):
    spec = _minimal_spec()
    del spec["sections"][0]["blocks"]
    out = tmp_path / "report.html"
    result = _render(spec, out, "--check")
    assert result.returncode != 0, "validation gate accepted a malformed spec"
    assert not out.exists(), "--check must validate without writing output"


def _chart_spec() -> dict:
    """Minimal spec with one real chart (bar family), synthetic data only."""
    spec = _minimal_spec()
    spec["datasets"] = {
        "signals": {
            "columns": [
                {"key": "name", "label": "信号", "type": "text"},
                {"key": "score", "label": "评分", "type": "number", "decimals": 1},
            ],
            "rows": [
                {"name": "动量", "score": 3.2},
                {"name": "价值", "score": 2.1},
                {"name": "质量", "score": 1.4},
            ],
        }
    }
    spec["charts"] = {
        "signal-scores": {
            "type": "bar",
            "title": "信号评分对比",
            "unit": "评分（0-5）",
            "period": "2026-12 测试夹具",
            "caption": "合成测试数据，仅用于门禁验证。",
            "dataset": "signals",
            "category": "name",
            "value": "score",
        }
    }
    spec["sections"][0]["blocks"].append({"type": "chart", "chart": "signal-scores"})
    return spec


def test_chart_report_passes_runtime_presence_gate(tmp_path):
    out = tmp_path / "report.html"
    result = _render(_chart_spec(), out)
    assert result.returncode == 0, result.stderr
    html = out.read_text(encoding="utf-8")
    assert "data-chart-host" in html
    upload_report.assert_self_contained(html)
    upload_report.assert_runtime_present(html)


def test_tables_only_report_passes_runtime_presence_gate(tmp_path):
    out = tmp_path / "report.html"
    result = _render(_minimal_spec(), out)
    assert result.returncode == 0, result.stderr
    upload_report.assert_runtime_present(out.read_text(encoding="utf-8"))


class TestVendorPointerFallback:
    """R2 renderer robustness: path-text vendor must never be inlined as JS."""

    @pytest.fixture
    def pointer_root(self, tmp_path: Path) -> Path:
        # shared_with is relative to the vendor dir: vendor/../.. must land on
        # the root holding html-report/, mirroring the real skills/ layout.
        engine = tmp_path / "engine"
        vendor = engine / "vendor"
        vendor.mkdir(parents=True)
        (vendor / "echarts.custom.min.js").write_text(POINTER_TEXT, encoding="utf-8")
        shutil.copyfile(ENGINE_DIR / "vendor" / "manifest.json", vendor / "manifest.json")
        asset = tmp_path / "html-report" / "scripts" / "reports" / "assets" / "echarts.min.js"
        asset.parent.mkdir(parents=True)
        shutil.copyfile(SHARED_ASSET, asset)
        return engine

    def test_pointer_resolves_real_bundle_via_shared_with(self, pointer_root):
        runtime = engine_renderer._read_echarts_runtime(pointer_root)
        assert len(runtime) > 1_000_000
        assert "_echarts_instance_" in runtime

    def test_both_pointers_fail_loud(self, pointer_root):
        asset = pointer_root.parent / "html-report" / "scripts" / "reports" / "assets" / "echarts.min.js"
        asset.write_text(POINTER_TEXT, encoding="utf-8")
        with pytest.raises(ValueError, match="both path pointers"):
            engine_renderer._read_echarts_runtime(pointer_root)

    def test_shared_sha_mismatch_fails_loud(self, pointer_root):
        asset = pointer_root.parent / "html-report" / "scripts" / "reports" / "assets" / "echarts.min.js"
        asset.write_bytes(b"corrupted-but-not-a-pointer" * 100)
        with pytest.raises(ValueError, match="sha256"):
            engine_renderer._read_echarts_runtime(pointer_root)

    def test_missing_shared_fails_loud(self, pointer_root):
        asset = pointer_root.parent / "html-report" / "scripts" / "reports" / "assets" / "echarts.min.js"
        asset.unlink()
        with pytest.raises(ValueError, match="unreadable"):
            engine_renderer._read_echarts_runtime(pointer_root)

    def test_real_vendor_file_reads_directly(self, tmp_path):
        vendor = tmp_path / "vendor"
        vendor.mkdir()
        shutil.copyfile(SHARED_ASSET, vendor / "echarts.custom.min.js")
        runtime = engine_renderer._read_echarts_runtime(tmp_path)
        assert "_echarts_instance_" in runtime

    def test_flattened_checkout_renders_self_healed_report(self, tmp_path):
        """End-to-end: copy the engine, flatten its vendor, render via the CLI."""
        engine_copy = tmp_path / "engine"
        shutil.copytree(ENGINE_DIR, engine_copy)
        (engine_copy / "vendor" / "echarts.custom.min.js").write_text(POINTER_TEXT, encoding="utf-8")
        sibling = tmp_path / "html-report" / "scripts" / "reports" / "assets" / "echarts.min.js"
        sibling.parent.mkdir(parents=True)
        shutil.copyfile(SHARED_ASSET, sibling)
        out = tmp_path / "report.html"
        spec_path = tmp_path / "spec.json"
        spec_path.write_text(json.dumps(_chart_spec(), ensure_ascii=False), encoding="utf-8")
        result = subprocess.run(
            [
                sys.executable,
                "-B",
                str(engine_copy / "scripts" / "render_html_report.py"),
                str(spec_path),
                str(out),
            ],
            capture_output=True,
            text=True,
            timeout=RENDER_TIMEOUT_S,
            check=False,
        )
        assert result.returncode == 0, result.stderr
        html = out.read_text(encoding="utf-8")
        scripts = re.findall(r"<script>([\s\S]*?)</script>", html)
        assert scripts, "rendered report carries no inline script"
        assert all(POINTER_TEXT not in body[:200] for body in scripts), "path text inlined as script"
        upload_report.assert_runtime_present(html)
