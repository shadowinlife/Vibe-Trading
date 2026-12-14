"""Startup warmup governance contract (VT-IMG-0003 / cross-repo ticket 0018).

Structural fixes for the intermittent >300s entry warmup tail latency:

(a) the opencode models-catalog fetch is disabled and fail-fast bounded, so a
    silently-dropped SNI connection can never stall bootstrap;
(b) the VT Python tree is byte-compiled at build time, so the startup window
    pays no first-import compile cost and writes no runtime ``.pyc``;
(d) the strategy-run entry starts in parallel with opencode bootstrap, so its
    ``/health`` is not prefixed on ``VT MCP connected`` while the MCP gate keeps
    its FATAL supervision semantics; entry liveness is also checked during the
    settle/warmup phase so a parallel entry death still fast-fails.

(c) (scipy/pandas lazy imports off the boot path) is covered by the agent-side
REST/contract tests and the boot import measurement, not by this image-wiring
suite.

These inspect the shipped files so a regression fails without a Docker build,
matching ``test_entrypoint_supervision.py``. The runtime guarantees (zero
download, four-marker readiness, no runtime ``.pyc`` writes) are proven on the
built image by ``scripts/check_startup_readiness.sh``.
"""

from __future__ import annotations

from pathlib import Path

import pytest

OPENCODE_AGENT_DIR = Path(__file__).resolve().parents[1]
ENTRYPOINT_PATH = OPENCODE_AGENT_DIR / "entrypoint.sh"
DOCKERFILE_PATH = OPENCODE_AGENT_DIR / "Dockerfile"


@pytest.fixture(scope="module")
def entrypoint() -> str:
    return ENTRYPOINT_PATH.read_text(encoding="utf-8")


@pytest.fixture(scope="module")
def dockerfile() -> str:
    return DOCKERFILE_PATH.read_text(encoding="utf-8")


def test_models_catalog_fetch_is_disabled_and_fail_fast_bounded(dockerfile: str) -> None:
    # (a) The disable flag gates both the fallback fetch and the background
    # refresh in opencode 1.19.x models-dev.ts. The dead-loopback URL is the
    # independent bound: an accidental fetch fails instantly, never hangs.
    assert "OPENCODE_DISABLE_MODELS_FETCH=1" in dockerfile
    assert "OPENCODE_MODELS_URL=http://127.0.0.1:1" in dockerfile
    # The catalog is pinned to a HOME-independent absolute path so a pod whose
    # HOME differs from the image user still loads it from disk (zero network).
    assert "OPENCODE_MODELS_PATH=/opt/opencode/models.json" in dockerfile
    assert "curl -sfL https://models.opencode.ai/api.json -o /opt/opencode/models.json" in dockerfile
    # A non-catalog download body must fail the build, not ship a broken catalog.
    assert "json.load(open('/opt/opencode/models.json'))" in dockerfile


def test_vt_python_tree_is_byte_compiled_at_build_time(dockerfile: str) -> None:
    # (b) compileall pre-bakes bytecode; a+rX keeps it readable by the opencode
    # runtime user without granting write (no startup-window .pyc writes). The
    # find assertion fails the build when no bytecode was produced.
    assert "python3 -m compileall -q /opt/vibe-trading" in dockerfile
    assert "chmod -R a+rX /opt/vibe-trading" in dockerfile
    assert "find /opt/vibe-trading -name '*.pyc' -print -quit" in dockerfile


def test_entry_starts_before_the_mcp_gate(entrypoint: str) -> None:
    # (d) The entry launch must precede the settle sleep and the MCP gate, so
    # entry /health answers during bootstrap rather than after MCP convergence.
    entry_launch = entrypoint.index("/opt/venv/bin/python /opt/vibe-trading/agent/strategy_run_server.py")
    settle_sleep = entrypoint.index("\nsleep 20\n")
    mcp_gate = entrypoint.index("vt_mcp_connected()")
    assert entry_launch < settle_sleep < mcp_gate


def test_entry_health_gate_and_mcp_fatal_are_both_preserved(entrypoint: str) -> None:
    # (d) Parallel start must not weaken supervision: the entry /health gate and
    # the MCP FATAL gate both still fail the container.
    assert 'curl -sf --max-time 2 "$ENTRY_HEALTH_URL"' in entrypoint
    assert "refusing to serve opencode without the strategy-run entry" in entrypoint
    assert "refusing to serve without the finance tool surface" in entrypoint
    # The MCP gate now also fails fast if the parallel entry dies during it.
    assert "strategy-run entry exited before the VT MCP server connected" in entrypoint


def test_signal_traps_installed_once_both_children_exist(entrypoint: str) -> None:
    # (d) With the entry started early, the TERM/INT traps are installed right
    # after both PIDs exist (before the settle sleep), so a shutdown signal
    # during bootstrap stops both children cleanly.
    entry_pid = entrypoint.index("ENTRY_PID=$!")
    term_trap = entrypoint.index("trap 'shutdown_and_exit 143' TERM")
    settle_sleep = entrypoint.index("\nsleep 20\n")
    assert entry_pid < term_trap < settle_sleep


def test_entry_liveness_checked_during_bootstrap(entrypoint: str) -> None:
    # (d) Parallel start must not open a fast-fail blind window: entry liveness is
    # checked after the settle sleep and after the warmup probe, not only inside
    # the MCP gate loop, so an entry death during bootstrap still FATALs promptly.
    assert "strategy-run entry exited during bootstrap settle" in entrypoint
    assert "strategy-run entry exited during bootstrap warmup" in entrypoint
