# stk_daily

A 股日线（未复权 OHLCV），轻量行情查询；估值/复权/技术指标用 stk_factor_pro

| 项 | 值 |
|---|---|
| 领域 | `market` |
| 资产类别 | `stock` |
| 粒度 | 标的-交易日 |
| 主键 | `ts_code`, `trade_date` |
| 日期列 | `trade_date`（Date） |
| 数据水位 | 2026-12-16（落后 0 自然日） |
| 新鲜度 SLA | 1 天 |
| 权威行情表 | 否 |
| 可估值 | 否 |
| 状态 | ok |
| 行数 | 14,717,717 |
| 列数 | 11 |

## 单位

| 列 | 单位 |
|---|---|
| `vol` | 手 |
| `amount` | 千元 |

## 注意事项

- 列注释未登记，单位按 Tushare daily 口径（vol 手、amount 千元）

## 相关表

[`stk_factor_pro`](stk_factor_pro.md), [`stk_adj_factor`](stk_adj_factor.md)

## 列清单（11 列，有注释 0 列）

| # | 列 | 类型 | 注释 |
|---:|---|---|---|
| 1 | `ts_code` | `String` | — |
| 2 | `trade_date` | `Date` | — |
| 3 | `open` | `Float64` | — |
| 4 | `high` | `Float64` | — |
| 5 | `low` | `Float64` | — |
| 6 | `close` | `Float64` | — |
| 7 | `pre_close` | `Float64` | — |
| 8 | `change` | `Float64` | — |
| 9 | `pct_chg` | `Float64` | — |
| 10 | `vol` | `Float64` | — |
| 11 | `amount` | `Float64` | — |

> 本表列注释未登记。单位/口径以 `RULES.md` R7 为准，仍不确定时在结论中标注「单位未登记」。
