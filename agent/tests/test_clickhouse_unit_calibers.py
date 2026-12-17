"""139-table caliber assertions for the ClickHouse unit registry (spec §2).

Pins the three money-flow unit systems against the authoritative
``schema/clickhouse/comments.yaml``:

* ``stk_moneyflow`` / ``stk_moneyflow_dc`` amounts are 万元 (×10⁴ → 元);
* ``stk_moneyflow_ind_dc`` amounts are 元 (factor 1);
* ``stk_moneyflow_ind_ths`` / ``stk_moneyflow_cnt_ths`` amounts are 亿元
  (×10⁸ → 元) — the multiplier the 57-table registry lacked;
* ``stk_moneyflow_hsgt`` northbound raw unit is 百万元 with a million-CNY
  output factor of 1 (#1484);
* ``stk_weekly`` / ``stk_monthly`` ``pct_chg`` is a raw ratio, not a percent.

Every assertion reads machine-consumed values (factors, unit strings) from
the real yaml — never the embedded fallback — so a COMMENT edit that breaks
a caliber fails here loudly.
"""

from __future__ import annotations

import pytest

from src import clickhouse_units as cu


@pytest.fixture()
def registry() -> cu.UnitRegistry:
    """The authoritative comments.yaml registry (never the fallback)."""
    loaded = cu.load_registry()
    assert loaded.source != "embedded-fallback", (
        "caliber tests must read schema/clickhouse/comments.yaml, "
        "not the embedded fallback"
    )
    return loaded


@pytest.mark.parametrize(
    ("unit", "expected"),
    [
        ("万亿元", 1_000_000_000_000.0),
        ("trillion CNY", 1_000_000_000_000.0),
        ("亿元", 100_000_000.0),
        ("100M CNY", 100_000_000.0),
        ("hundred-million CNY", 100_000_000.0),
        ("百万元 (million CNY)", 1_000_000.0),
        ("万元 (ten-thousand CNY)", 10_000.0),
        ("千元 (thousand CNY)", 1_000.0),
        ("yuan (CNY)", 1.0),
        ("元", 1.0),
    ],
)
def test_money_unit_multipliers_and_ordering(unit: str, expected: float) -> None:
    """Longest-unit-first: 万亿元⊃亿元⊃元 and hundred-million⊃million resolve correctly."""
    assert cu.money_unit_to_yuan_factor(unit) == expected


def test_macro_sf_month_endval_is_wan_yi_yuan(registry: cu.UnitRegistry) -> None:
    """macro_sf_month.stk_endval stores 万亿元 (×10¹²), not 亿元 — substring guard."""
    assert registry.money_factor_to_yuan("macro_sf_month", "stk_endval") == 1e12


@pytest.mark.parametrize(
    "column",
    [
        "net_amount",
        "buy_elg_amount",
        "buy_lg_amount",
        "buy_md_amount",
        "buy_sm_amount",
    ],
)
def test_ind_dc_amounts_are_plain_yuan(registry: cu.UnitRegistry, column: str) -> None:
    """stk_moneyflow_ind_dc stores 元 — factor 1, unlike stk_moneyflow_dc."""
    assert registry.money_factor_to_yuan("stk_moneyflow_ind_dc", column) == 1.0


@pytest.mark.parametrize("table", ["stk_moneyflow_ind_ths", "stk_moneyflow_cnt_ths"])
@pytest.mark.parametrize("column", ["net_buy_amount", "net_sell_amount", "net_amount"])
def test_ths_industry_and_concept_amounts_are_yi_yuan(
    registry: cu.UnitRegistry, table: str, column: str
) -> None:
    """THS industry/concept flow amounts store 亿元 — factor ×10⁸."""
    assert registry.money_factor_to_yuan(table, column) == 100_000_000.0


def test_stk_moneyflow_amounts_are_wan_yuan(registry: cu.UnitRegistry) -> None:
    """Every stk_moneyflow amount column keeps the verified ×10⁴ contract."""
    for column in cu.MONEYFLOW_AMOUNT_COLUMNS:
        assert registry.money_factor_to_yuan("stk_moneyflow", column) == 10_000.0


def test_moneyflow_dc_amounts_are_wan_yuan(registry: cu.UnitRegistry) -> None:
    """stk_moneyflow_dc (per-stock DC flow) is 万元, not ind_dc's 元."""
    assert registry.money_factor_to_yuan("stk_moneyflow_dc", "net_amount") == 10_000.0


def test_hsgt_northbound_raw_million_output_factor_one(
    registry: cu.UnitRegistry, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Raw 百万元 confirmed by metadata; million-CNY output factor stays 1."""
    for column in cu.NORTHBOUND_COLUMNS:
        assert (
            registry.money_factor_to_yuan("stk_moneyflow_hsgt", column) == 1_000_000.0
        )
    monkeypatch.setattr(cu, "_REGISTRY", registry, raising=False)
    assert cu.northbound_raw_to_million_factor() == 1.0


@pytest.mark.parametrize("table", ["stk_weekly", "stk_monthly"])
def test_weekly_monthly_pct_chg_is_raw_ratio(
    registry: cu.UnitRegistry, table: str
) -> None:
    """Weekly/monthly pct_chg is a raw decimal (×100 for %), not a percent."""
    assert registry.unit(table, "pct_chg") == "ratio"
    assert registry.money_factor_to_yuan(table, "pct_chg") is None
