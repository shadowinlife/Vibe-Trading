"""Sandbox attribution header delivery to the control-plane LLM egress proxy.

The proxy fail-closes with a unified 401 when ``x-sandbox-id`` is missing, so
every OpenAI-compatible client built in egress-proxy mode must carry it, while
direct provider endpoints must never receive it. Two construction seams exist:
``build_llm`` (swarm, sessions, tools) and the OCR engine's raw SDK client.
"""

from __future__ import annotations

import os
from typing import Any
from unittest.mock import patch

import pytest

from src.config.accessor import get_env_config
from src.product.tool_policy import ToolPolicy
from src.providers import settings as _provider_configuration
from src.providers.adapters import openai as openai_adapter
from src.providers.llm import build_llm
from src.providers.request_guards import egress_attribution_headers
from src.tools.ocr.llm_vision_ocr import LlmVisionOcrEngine


_PROXY_BASE = "http://proxy.invalid/llm/v1"
_DIRECT_BASE = "https://dashscope.aliyuncs.com/compatible-mode/v1"
_HOSTNAME = "opencode-poc-test"


@pytest.fixture(autouse=True)
def _pin_dotenv_guard(monkeypatch: pytest.MonkeyPatch) -> None:
    """Mark the dotenv as loaded so build_llm never reads a real .env."""
    monkeypatch.setattr(_provider_configuration, "_dotenv_loaded", True)


def _proxy_env(**overrides: str) -> dict[str, str]:
    env = {
        "LANGCHAIN_PROVIDER": "dashscope",
        "LANGCHAIN_MODEL_NAME": "qwen3.8-max",
        "DASHSCOPE_API_KEY": "sk-egress-test",
        "DASHSCOPE_BASE_URL": _PROXY_BASE,
        "LLM_BASE_URL": _PROXY_BASE,
        "HOSTNAME": _HOSTNAME,
    }
    env.update(overrides)
    return {k: v for k, v in env.items() if v is not None}


def _capture_kwargs(env: dict[str, str]) -> dict[str, Any]:
    """Run build_llm in a replaced environment and return the adapter kwargs."""
    captured: dict[str, Any] = {}

    class _FakeChatOpenAI:
        def __init__(self, **kwargs: Any) -> None:
            captured.update(kwargs)

    with patch.dict(os.environ, env, clear=True):
        with patch.object(openai_adapter, "ChatOpenAIWithReasoning", _FakeChatOpenAI):
            build_llm(policy=ToolPolicy.from_config(get_env_config()))
    return captured


@pytest.mark.parametrize(
    ("base_url", "environment", "expected"),
    [
        (_PROXY_BASE, {"LLM_BASE_URL": _PROXY_BASE, "HOSTNAME": _HOSTNAME}, {"x-sandbox-id": _HOSTNAME}),
        (_DIRECT_BASE, {"LLM_BASE_URL": _PROXY_BASE, "HOSTNAME": _HOSTNAME}, {}),
        (_PROXY_BASE, {"HOSTNAME": _HOSTNAME}, {}),
        (_PROXY_BASE, {"LLM_BASE_URL": _PROXY_BASE}, {}),
        (_PROXY_BASE, {"LLM_BASE_URL": _PROXY_BASE, "HOSTNAME": ""}, {}),
        (None, {"LLM_BASE_URL": _PROXY_BASE, "HOSTNAME": _HOSTNAME}, {}),
        ("", {"LLM_BASE_URL": _PROXY_BASE, "HOSTNAME": _HOSTNAME}, {}),
    ],
)
def test_helper_injects_only_for_the_proxy_endpoint(
    base_url: str | None, environment: dict[str, str], expected: dict[str, str]
) -> None:
    assert egress_attribution_headers(base_url, environment) == expected


@pytest.mark.parametrize("provider", ["dashscope", "qwen"])
def test_build_llm_injects_attribution_in_proxy_mode(provider: str) -> None:
    kwargs = _capture_kwargs(_proxy_env(LANGCHAIN_PROVIDER=provider))
    assert kwargs["default_headers"]["x-sandbox-id"] == _HOSTNAME


def test_build_llm_direct_mode_omits_attribution() -> None:
    kwargs = _capture_kwargs(_proxy_env(DASHSCOPE_BASE_URL=_DIRECT_BASE))
    assert "x-sandbox-id" not in (kwargs.get("default_headers") or {})


def test_build_llm_unbridged_env_omits_attribution() -> None:
    env = _proxy_env()
    del env["DASHSCOPE_BASE_URL"]
    kwargs = _capture_kwargs(env)
    assert "x-sandbox-id" not in (kwargs.get("default_headers") or {})


def test_build_llm_without_llm_base_url_omits_attribution() -> None:
    env = _proxy_env()
    del env["LLM_BASE_URL"]
    kwargs = _capture_kwargs(env)
    assert "x-sandbox-id" not in (kwargs.get("default_headers") or {})


def test_build_llm_empty_hostname_omits_attribution() -> None:
    kwargs = _capture_kwargs(_proxy_env(HOSTNAME=""))
    assert "x-sandbox-id" not in (kwargs.get("default_headers") or {})


def test_build_llm_preserves_catalog_headers() -> None:
    kwargs = _capture_kwargs(
        _proxy_env(
            LANGCHAIN_PROVIDER="nvidia",
            LANGCHAIN_MODEL_NAME="nvidia/nemotron-3-ultra-550b-a55b",
            NVIDIA_API_KEY="nvapi-egress-test",
            NVIDIA_BASE_URL=_PROXY_BASE,
        )
    )
    headers = kwargs["default_headers"]
    assert headers["x-sandbox-id"] == _HOSTNAME
    assert headers["User-Agent"] and "{user_agent}" not in headers["User-Agent"]


def _ocr_config(base_url: str) -> dict[str, str]:
    return {"provider": "dashscope", "base_url": base_url, "api_key": "sk-egress-test", "model": "qwen3.8-max"}


def test_ocr_client_carries_attribution_in_proxy_mode() -> None:
    with patch.dict(os.environ, {"LLM_BASE_URL": _PROXY_BASE, "HOSTNAME": _HOSTNAME}, clear=True):
        client = LlmVisionOcrEngine()._get_client(_ocr_config(_PROXY_BASE))
    assert client.default_headers.get("x-sandbox-id") == _HOSTNAME


def test_ocr_client_direct_mode_omits_attribution() -> None:
    with patch.dict(os.environ, {"LLM_BASE_URL": _PROXY_BASE, "HOSTNAME": _HOSTNAME}, clear=True):
        client = LlmVisionOcrEngine()._get_client(_ocr_config(_DIRECT_BASE))
    assert "x-sandbox-id" not in client.default_headers
