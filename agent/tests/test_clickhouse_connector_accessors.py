"""Accessor contracts for the 139-table ClickHouse connector seams.

Pins the table/field/parameter bindings of ``get_valuation``
(stk_daily_basic), ``get_adj_factor`` (stk_adj_factor), the
``get_price_data`` / ``get_financial_data`` router seams, and the
trade_calendar YYYYMMDD compaction — with a recording connector double,
no network. A query aimed at the wrong table or a dashed calendar bound
(the silent-empty misread) fails here.
"""

from __future__ import annotations

import pandas as pd

from src.clickhouse_connector import ClickHouseConnector


class _RecordingConnector(ClickHouseConnector):
    """Connector double that records (sql, params) instead of querying."""

    def __init__(self) -> None:
        super().__init__(host="127.0.0.1", port=1, database="ashare")
        self.calls: list[tuple[str, dict[str, str]]] = []

    def query(self, sql: str, params: dict[str, str] | None = None) -> pd.DataFrame:
        self.calls.append((sql, dict(params or {})))
        return pd.DataFrame()


def test_get_valuation_defaults_query_stk_daily_basic() -> None:
    connector = _RecordingConnector()
    connector.get_valuation("600519.SH", "2024-01-01", "2024-01-31")

    sql, params = connector.calls[-1]
    assert "FROM stk_daily_basic" in sql
    assert len(ClickHouseConnector._VALUATION_DEFAULT_FIELDS) == 16
    for field in ClickHouseConnector._VALUATION_DEFAULT_FIELDS:
        assert field in sql
    assert params == {
        "param_ts_code": "600519.SH",
        "param_start_date": "2024-01-01",
        "param_end_date": "2024-01-31",
    }


def test_get_valuation_honors_custom_fields() -> None:
    connector = _RecordingConnector()
    connector.get_valuation(
        "600519.SH", "2024-01-01", "2024-01-31", fields=["pe_ttm", "pb"]
    )

    sql, _ = connector.calls[-1]
    assert "pe_ttm" in sql and "pb" in sql
    assert "total_mv" not in sql


def test_get_adj_factor_queries_stk_adj_factor() -> None:
    connector = _RecordingConnector()
    connector.get_adj_factor("600519.SH", "2024-01-01", "2024-01-31")

    sql, params = connector.calls[-1]
    assert "FROM stk_adj_factor" in sql
    assert "SELECT ts_code, trade_date, adj_factor" in sql
    assert params["param_ts_code"] == "600519.SH"
    assert params["param_start_date"] == "2024-01-01"
    assert params["param_end_date"] == "2024-01-31"


def test_price_data_seam_delegates_to_daily_bars() -> None:
    connector = _RecordingConnector()
    connector.get_price_data("600519.SH", "2024-01-01", "2024-01-31")

    sql, params = connector.calls[-1]
    assert "FROM stk_factor_pro" in sql
    assert params["param_ts_code"] == "600519.SH"


def test_financial_data_seam_delegates_to_indicators() -> None:
    connector = _RecordingConnector()
    connector.get_financial_data("600519.SH", periods=4)

    sql, params = connector.calls[-1]
    assert "FROM fin_indicator" in sql
    assert params["param_periods"] == "4"


def test_trade_calendar_compacts_dashed_bounds() -> None:
    """cal_date stores YYYYMMDD; dashed bounds must be compacted, not passed."""
    connector = _RecordingConnector()
    connector.get_trade_calendar("2024-01-01", "2024-01-31")

    _, params = connector.calls[-1]
    assert params["param_start_date"] == "20240101"
    assert params["param_end_date"] == "20240131"


def test_trade_calendar_keeps_compact_bounds() -> None:
    connector = _RecordingConnector()
    connector.get_trade_calendar("20240101", "20240131")

    _, params = connector.calls[-1]
    assert params["param_start_date"] == "20240101"
    assert params["param_end_date"] == "20240131"
