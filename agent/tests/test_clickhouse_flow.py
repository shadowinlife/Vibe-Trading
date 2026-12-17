"""Integration tests for ClickHouse-backed flow data adapters.

Each CH flow function (fetch_fund_flow_ch, fetch_margin_trading_ch,
fetch_dragon_tiger_ch, fetch_northbound_flow_ch) is tested against a
live ClickHouse instance when available.  When CH is unreachable the
tests are skipped via ``pytest.mark.skipif``.

The fallback test (test 5) mocks CH as unreachable and verifies the
tushare fallback path.
"""

from __future__ import annotations

from types import SimpleNamespace
from unittest.mock import patch

import pandas as pd
import pytest

from src.clickhouse_connector import ClickHouseConnector
from src.tools.clickhouse_fallbacks import (
    fetch_dragon_tiger_ch,
    fetch_fund_flow_ch,
    fetch_margin_trading_ch,
    fetch_northbound_flow_ch,
)

# ---------------------------------------------------------------------------
# Lazy, cached CH-reachability flag (evaluated once at module load).
# The first ``skipif`` decorator calls ``_ch_is_reachable()`` and the
# result is cached so subsequent decorators are instant.
# ---------------------------------------------------------------------------

_CH_REACHABLE: bool | None = None


def _ch_is_reachable() -> bool:
    """Return True if a live ClickHouse instance responds to a health check.

    The result is cached at module level so the collection-time probe
    runs at most once.
    """
    global _CH_REACHABLE
    if _CH_REACHABLE is not None:
        return _CH_REACHABLE
    try:
        _CH_REACHABLE = ClickHouseConnector().health_check()
    except Exception:
        _CH_REACHABLE = False
    return _CH_REACHABLE


def _mock_ch_connector_unreachable():
    """Return a context manager that makes ClickHouseConnector() raise."""
    return patch.object(
        ClickHouseConnector,
        "__init__",
        side_effect=OSError("CH unreachable"),
    )


# ---------------------------------------------------------------------------
# Test 1 — Fund flow
# ---------------------------------------------------------------------------


@pytest.mark.skipif(not _ch_is_reachable(), reason="ClickHouse is unreachable")
class TestFetchFundFlowCh:
    """Verify the ClickHouse fund-flow adapter against a live instance."""

    def test_fetch_fund_flow_ch(self):
        """Returns the expected envelope shape with clickhouse source."""
        result = fetch_fund_flow_ch("600519.SH", days=30)
        assert isinstance(result, dict)
        assert result["symbol"] == "600519.SH"
        assert result["ts_code"] == "600519.SH"
        assert result["source"] == "clickhouse"
        assert isinstance(result["rows"], list)
        for row in result["rows"]:
            assert isinstance(row, dict)
            assert "timestamp" in row
            assert "main" in row
            assert "small" in row
            assert "medium" in row
            assert "large" in row
            assert "super_large" in row
            for key in ("main", "small", "medium", "large", "super_large"):
                assert isinstance(row[key], (float, int, type(None)))


# ---------------------------------------------------------------------------
# Test 2 — Margin trading
# ---------------------------------------------------------------------------


@pytest.mark.skipif(not _ch_is_reachable(), reason="ClickHouse is unreachable")
class TestFetchMarginTradingCh:
    """Verify the ClickHouse margin-trading adapter against a live instance."""

    def test_fetch_margin_trading_ch(self):
        """Returns the expected envelope shape."""
        result = fetch_margin_trading_ch("000001.SZ", days=30)
        assert isinstance(result, dict)
        assert result["code"] == "000001"
        assert result["ts_code"] == "000001.SZ"
        assert isinstance(result["rows"], list)
        for row in result["rows"]:
            assert isinstance(row, dict)
            assert "trade_date" in row
            assert "financing_balance" in row
            assert "financing_buy" in row
            assert "financing_repay" in row
            assert "short_balance" in row
            assert "short_volume" in row
            assert "margin_total_balance" in row


# ---------------------------------------------------------------------------
# Test 3 — Dragon-tiger board
# ---------------------------------------------------------------------------


@pytest.mark.skipif(not _ch_is_reachable(), reason="ClickHouse is unreachable")
class TestFetchDragonTigerCh:
    """Verify the ClickHouse dragon-tiger adapter against a live instance."""

    def test_fetch_dragon_tiger_ch(self):
        """Returns the expected envelope shape for a given date + code."""
        result = fetch_dragon_tiger_ch("2024-01-02", "600519.SH")
        assert isinstance(result, dict)
        assert "date" in result
        assert "count" in result
        assert isinstance(result["count"], int)
        assert "appearances" in result
        assert isinstance(result["appearances"], list)
        if result["appearances"]:
            first = result["appearances"][0]
            assert isinstance(first, dict)
            assert "code" in first
            assert "name" in first


# ---------------------------------------------------------------------------
# Test 4 — Northbound flow
# ---------------------------------------------------------------------------


@pytest.mark.skipif(not _ch_is_reachable(), reason="ClickHouse is unreachable")
class TestFetchNorthboundFlowCh:
    """Verify the ClickHouse northbound-flow adapter against a live instance."""

    def test_fetch_northbound_flow_ch(self):
        """Returns the expected envelope shape (million CNY, #1484 boundary)."""
        result = fetch_northbound_flow_ch(lookback_days=30)
        assert isinstance(result, dict)
        assert result["unit"] == "CNY million"
        assert result["lookback_days"] == 30
        assert "2024-08-19" in result["note"]
        assert "realtime" in result
        assert isinstance(result["realtime"], dict)
        for key in (
            "shanghai_connect",
            "shenzhen_connect",
            "total",
            "turnover_shanghai",
            "turnover_shenzhen",
            "turnover_total",
        ):
            assert key in result["realtime"]
        assert "history" in result
        assert isinstance(result["history"], list)
        for row in result["history"]:
            assert isinstance(row, dict)
            assert "trade_date" in row
            assert "shanghai_connect" in row
            assert "shenzhen_connect" in row
            assert "total" in row
            assert "turnover_shanghai" in row
            assert "turnover_shenzhen" in row
            assert "turnover_total" in row


class TestOfflineComponentSources:
    def test_direct_margin_payload_is_clickhouse_labelled(self):
        frame = pd.DataFrame(
            [
                {
                    "trade_date": "20240103",
                    "rzye": 1.0,
                    "rzmre": 2.0,
                    "rzche": 3.0,
                    "rqye": 4.0,
                    "rqyl": 5.0,
                    "rzrqye": 6.0,
                }
            ]
        )
        connector = SimpleNamespace(get_margin=lambda *_, **__: frame)
        with patch(
            "src.tools.clickhouse_fallbacks.ClickHouseConnector",
            return_value=connector,
        ):
            result = fetch_margin_trading_ch("000001.SZ", days=30)

        assert result == {
            "code": "000001",
            "ts_code": "000001.SZ",
            "source": "clickhouse",
            "rows": [
                {
                    "trade_date": "2024-01-03",
                    "financing_balance": 1.0,
                    "financing_buy": 2.0,
                    "financing_repay": 3.0,
                    "short_balance": 4.0,
                    "short_volume": 5.0,
                    "margin_total_balance": 6.0,
                }
            ],
        }

    def test_dragon_tiger_reads_renamed_pct_chg_column(self):
        """stk_top_list spells the percent column pct_chg (139-table rename).

        The pre-rename ``pct_change`` read returned None for every row; this
        pins the renamed column at the adapter boundary.
        """
        frame = pd.DataFrame(
            [
                {
                    "trade_date": "2024-01-02",
                    "ts_code": "600519.SH",
                    "name": "贵州茅台",
                    "close": 1700.0,
                    "pct_chg": 5.2,
                    "net_amount": 1.0,
                    "l_buy": 2.0,
                    "l_sell": 1.0,
                    "amount": 3.0,
                    "reason": "日涨幅偏离值达7%",
                }
            ]
        )
        connector = SimpleNamespace(get_top_list=lambda *_, **__: frame)
        with patch(
            "src.tools.clickhouse_fallbacks.ClickHouseConnector",
            return_value=connector,
        ):
            result = fetch_dragon_tiger_ch("2024-01-02", None)

        assert result["source"] == "clickhouse"
        assert result["appearances"][0]["change_pct"] == 5.2

    def test_direct_northbound_payload_is_clickhouse_labelled(self):
        frame = pd.DataFrame(
            [{"trade_date": "20240816", "hgt": 1.0, "sgt": 2.0, "north_money": 3.0}]
        )
        connector = SimpleNamespace(get_moneyflow_hsgt=lambda **_: frame)
        with patch(
            "src.tools.clickhouse_fallbacks.ClickHouseConnector",
            return_value=connector,
        ):
            result = fetch_northbound_flow_ch(lookback_days=30)

        assert result["source"] == "clickhouse"
        assert result["unit"] == "CNY million"
        assert result["history"] == [
            {
                "trade_date": "2024-08-16",
                "shanghai_connect": 1.0,
                "shenzhen_connect": 2.0,
                "total": 3.0,
                "turnover_shanghai": None,
                "turnover_shenzhen": None,
                "turnover_total": None,
            }
        ]
        assert result["realtime"]["total"] == 3.0


# ---------------------------------------------------------------------------
# Test 5 — Fallback to tushare when CH is unreachable
# ---------------------------------------------------------------------------


class TestFallbackToTushare:
    """When CH is unreachable, each function falls back to the tushare adapter."""

    def test_fetch_fund_flow_falls_back(self):
        """CH unreachable → tushare fallback is called."""
        fallback = {
            "symbol": "600519.SH",
            "ts_code": "600519.SH",
            "source": "tushare",
            "rows": [{"timestamp": "2024-01-03", "main": 100.0}],
        }
        with (
            _mock_ch_connector_unreachable(),
            patch(
                "src.tools.clickhouse_fallbacks.tushare_fallbacks.fetch_fund_flow",
                return_value=fallback,
            ) as mock_fallback,
        ):
            result = fetch_fund_flow_ch("600519.SH", days=30)
        mock_fallback.assert_called_once_with("600519.SH", days=30)
        assert result["source"] == "tushare"

    def test_fetch_margin_trading_falls_back(self):
        """CH unreachable → tushare fallback is called."""
        fallback = {
            "code": "000001",
            "ts_code": "000001.SZ",
            "source": "tushare",
            "rows": [{"trade_date": "2024-01-03", "financing_balance": 1.0}],
        }
        with (
            _mock_ch_connector_unreachable(),
            patch(
                "src.tools.clickhouse_fallbacks.tushare_fallbacks.fetch_margin_trading",
                return_value=fallback,
            ) as mock_fallback,
        ):
            result = fetch_margin_trading_ch("000001.SZ", days=30)
        mock_fallback.assert_called_once_with("000001.SZ", days=30)
        assert result["code"] == "000001"
        assert result["source"] == "tushare"

    def test_fetch_dragon_tiger_falls_back(self):
        """CH unreachable → tushare fallback is called."""
        fallback = {
            "date": "2024-01-02",
            "count": 0,
            "appearances": [],
        }
        with (
            _mock_ch_connector_unreachable(),
            patch(
                "src.tools.clickhouse_fallbacks.tushare_fallbacks.fetch_dragon_tiger",
                return_value=fallback,
            ) as mock_fallback,
        ):
            result = fetch_dragon_tiger_ch("2024-01-02", "600519.SH")
        mock_fallback.assert_called_once_with("2024-01-02", "600519.SH")
        assert result["date"] == "2024-01-02"

    def test_fetch_northbound_flow_falls_back(self):
        """CH unreachable → tushare fallback is called."""
        fallback = {
            "unit": "CNY million",
            "lookback_days": 30,
            "source": "tushare",
            "note": "boundary 2024-08-19",
            "realtime": {
                "shanghai_connect": None,
                "shenzhen_connect": None,
                "total": None,
                "turnover_shanghai": None,
                "turnover_shenzhen": None,
                "turnover_total": None,
            },
            "history": [],
        }
        with (
            _mock_ch_connector_unreachable(),
            patch(
                "src.tools.clickhouse_fallbacks.tushare_fallbacks.fetch_northbound_flow",
                return_value=fallback,
            ) as mock_fallback,
        ):
            result = fetch_northbound_flow_ch(lookback_days=30)
        mock_fallback.assert_called_once_with(lookback_days=30)
        assert result["lookback_days"] == 30
        assert result["source"] == "tushare"
