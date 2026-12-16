"""VT-STRAT-0020: stream liveness is idle-based, not total-duration based.

A long analysis turn that keeps emitting chunks must complete even when its
total duration exceeds the idle window; only a genuinely silent stream is cut,
and that cut is retryable. These tests lock the caller-side decoupling
(SessionRequest and the swarm NodeModel), the idle-primary provider behavior,
the regeneration retry semantics, and both proxy/direct forms.
"""

from __future__ import annotations

import threading
import time

import pytest
from langchain_core.messages import AIMessageChunk

from src.kernel.contracts import LLMResponse
from src.providers.response import ProviderStreamError
from src.session.request import SessionRequest
from src.swarm.node import NodeModel, NodeStop
from tests.provider_helpers import chat_with_adapter


class _RecordingLLM:
    """ChatLLM stub that records the timeout/idle arguments it receives."""

    def __init__(self, content: str = "ok") -> None:
        self.calls: list[dict] = []
        self._content = content

    def stream_chat(self, messages, **kwargs):
        self.calls.append({"messages": messages, **kwargs})
        return LLMResponse(content=self._content)


class _FakeStream:
    """Minimal stream callbacks for SessionRequest.send."""

    def __init__(self) -> None:
        self.reset_count = 0
        self.events: list[tuple] = []

    def on_text(self, delta):
        pass

    def on_reasoning(self, delta):
        pass

    def on_waiting(self):
        pass

    def emit(self, kind, data):
        self.events.append((kind, data))

    def reset_for_retry(self):
        self.reset_count += 1


def _session_request(llm, timeout_seconds):
    return SessionRequest(
        llm=llm,
        cancel=threading.Event(),
        should_stop=lambda: False,
        record_usage=lambda *a, **k: None,
        recover_overflow=lambda *a, **k: None,
        timeout_seconds=timeout_seconds,
        backoff=lambda streak: 0.0,
        max_delay=lambda: 0.0,
    )


def _send(req, tmp_path, stream, messages=None):
    return req.send(
        messages or [{"role": "user", "content": "hi"}],
        None,
        stream,
        run_dir=tmp_path,
        trace=None,
        iteration=1,
        current_iter=1,
    )


def test_default_idle_window_is_300_seconds():
    from src.config.env_schema import AgentTuningConfig

    field = AgentTuningConfig.model_fields["vibe_trading_llm_timeout_seconds"]
    assert field.default == 300.0


@pytest.mark.parametrize("window", [300.0, 120.0])
def test_session_request_passes_idle_window_without_total_cap(tmp_path, window):
    llm = _RecordingLLM()
    req = _session_request(llm, lambda: window)
    response, _ = _send(req, tmp_path, _FakeStream())
    assert response.content == "ok"
    assert llm.calls[0]["timeout"] is None
    assert llm.calls[0]["idle_timeout_s"] == window


@pytest.mark.parametrize("disabled", [0.0, -1.0])
def test_session_request_disabled_window_passes_none(tmp_path, disabled):
    llm = _RecordingLLM()
    req = _session_request(llm, lambda: disabled)
    _send(req, tmp_path, _FakeStream())
    assert llm.calls[0]["timeout"] is None
    assert llm.calls[0]["idle_timeout_s"] is None


class _SlowAdapter:
    """Adapter whose stream spans longer than the idle window but never goes silent."""

    def __init__(self, chunks, gap):
        self._chunks = chunks
        self._gap = gap
        self.invoke_called = 0

    def bind_tools(self, tools):
        return self

    def stream(self, messages, config=None, **kwargs):
        for chunk in self._chunks:
            time.sleep(self._gap)
            yield chunk

    def invoke(self, messages, config=None, **kwargs):
        self.invoke_called += 1
        return AIMessageChunk(content="fallback")


class _SilentAdapter:
    """Adapter whose stream never emits a chunk until released."""

    def __init__(self):
        self.closed = False
        self.invoke_called = 0
        self._release = threading.Event()

    def bind_tools(self, tools):
        return self

    def stream(self, messages, config=None, **kwargs):
        return self

    def __iter__(self):
        return self

    def __next__(self):
        self._release.wait(2.0)
        raise StopIteration

    def close(self):
        self.closed = True
        self._release.set()

    def invoke(self, messages, config=None, **kwargs):
        self.invoke_called += 1
        return AIMessageChunk(content="fallback")


def _set_form(monkeypatch, proxy):
    if proxy:
        monkeypatch.setenv("LLM_BASE_URL", "http://127.0.0.1:9/v1")
        monkeypatch.setenv("HOSTNAME", "test-box")
    else:
        monkeypatch.delenv("LLM_BASE_URL", raising=False)


@pytest.mark.parametrize("proxy", [False, True])
def test_long_stream_with_continuous_chunks_completes(monkeypatch, proxy):
    # Total span 0.5s exceeds the 0.3s idle window, but every 0.05s gap is inside it.
    _set_form(monkeypatch, proxy)
    chunks = [AIMessageChunk(content=str(i)) for i in range(9)]
    chunks.append(AIMessageChunk(content="9", response_metadata={"finish_reason": "stop"}))
    adapter = _SlowAdapter(chunks, gap=0.05)
    client = chat_with_adapter(adapter)
    response = client.stream_chat([{"role": "user", "content": "hi"}], timeout=None, idle_timeout_s=0.3)
    assert response.content == "0123456789"
    assert adapter.invoke_called == 0


@pytest.mark.parametrize("proxy", [False, True])
def test_silent_stream_idle_timeout_is_retryable(monkeypatch, proxy):
    _set_form(monkeypatch, proxy)
    adapter = _SilentAdapter()
    client = chat_with_adapter(adapter)
    with pytest.raises(ProviderStreamError, match="idle timeout") as caught:
        client.stream_chat([{"role": "user", "content": "hi"}], timeout=None, idle_timeout_s=0.1)
    assert caught.value.retryable
    assert adapter.closed
    assert adapter.invoke_called == 0


def _node_model(llm, budget):
    stop = NodeStop(None, budget)
    return NodeModel(llm, stop, lambda *a: None, lambda *a: None)


def test_node_model_honors_idle_window_separately_from_node_budget():
    llm = _RecordingLLM()
    model = _node_model(llm, 1800.0)
    model.stream_chat(
        [{"role": "user", "content": "hi"}],
        timeout=None,
        idle_timeout_s=300.0,
        on_text_chunk=lambda d: None,
    )
    call = llm.calls[0]
    assert call["idle_timeout_s"] == 300.0
    assert call["timeout"] == pytest.approx(1800.0, abs=2.0)


def test_node_model_disabled_idle_falls_back_to_total():
    llm = _RecordingLLM()
    model = _node_model(llm, 1800.0)
    model.stream_chat(
        [{"role": "user", "content": "hi"}],
        timeout=None,
        idle_timeout_s=None,
        on_text_chunk=lambda d: None,
    )
    call = llm.calls[0]
    assert call["timeout"] == pytest.approx(1800.0, abs=2.0)
    assert call["idle_timeout_s"] == call["timeout"]


def test_node_model_total_bounded_by_node_budget():
    llm = _RecordingLLM()
    model = _node_model(llm, 60.0)
    model.stream_chat(
        [{"role": "user", "content": "hi"}],
        timeout=None,
        idle_timeout_s=300.0,
        on_text_chunk=lambda d: None,
    )
    call = llm.calls[0]
    assert call["timeout"] == pytest.approx(60.0, abs=2.0)
    assert call["idle_timeout_s"] == 300.0


class _FlakyRecordingLLM:
    """Fails the first attempt after emitting partial text, then succeeds."""

    def __init__(self):
        self.calls: list[dict] = []
        self._failed = False

    def stream_chat(self, messages, on_text_chunk=None, **kwargs):
        self.calls.append({"messages": messages, **kwargs})
        if not self._failed:
            self._failed = True
            if on_text_chunk:
                on_text_chunk("partial-from-failed-attempt")
            raise ProviderStreamError(provider="p", model="m", original=ConnectionResetError("reset"))
        return LLMResponse(content="final")


def test_retry_regenerates_from_original_messages_without_continuation(tmp_path):
    llm = _FlakyRecordingLLM()
    req = _session_request(llm, lambda: 300.0)
    stream = _FakeStream()
    response, _ = _send(req, tmp_path, stream, [{"role": "user", "content": "hi"}])
    assert response.content == "final"
    assert len(llm.calls) == 2
    assert stream.reset_count == 1
    # Retry regenerates from the same repaired input; partial text is not appended.
    assert llm.calls[0]["messages"] == llm.calls[1]["messages"]
    assert all("partial-from-failed-attempt" not in str(m.get("content", "")) for m in llm.calls[1]["messages"])
    assert llm.calls[0]["timeout"] is None and llm.calls[1]["timeout"] is None
    assert llm.calls[0]["idle_timeout_s"] == 300.0
    assert any(d.get("reason") == "provider_stream_retry" for _, d in stream.events)
