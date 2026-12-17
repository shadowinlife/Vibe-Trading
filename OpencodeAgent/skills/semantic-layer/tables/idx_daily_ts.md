# idx_daily_ts

指数日线（Tushare index_daily，3261 万行）

| 项 | 值 |
|---|---|
| 领域 | `index` |
| 资产类别 | `index` |
| 粒度 | 标的-交易日 |
| 主键 | `ts_code`, `trade_date` |
| 日期列 | `trade_date`（Date） |
| 数据水位 | 2026-12-16（落后 0 自然日） |
| 新鲜度 SLA | 1 天 |
| 权威行情表 | 否 |
| 可估值 | 否 |
| 状态 | ok |
| 行数 | 32,612,238 |
| 列数 | 11 |

## 单位

| 列 | 单位 |
|---|---|
| `vol` | 手 |
| `amount` | 千元 |

## 注意事项

- 列注释未登记，单位按 Tushare index_daily 口径（vol 手、amount 千元）

## 相关表

[`idx_factor_pro`](idx_factor_pro.md), [`idx_info`](idx_info.md)

## 列清单（11 列，有注释 0 列）

| # | 列 | 类型 | 注释 |
|---:|---|---|---|
| 1 | `ts_code` | `String` | — |
| 2 | `trade_date` | `Date` | — |
| 3 | `close` | `Nullable(Float64)` | — |
| 4 | `open` | `Nullable(Float64)` | — |
| 5 | `high` | `Nullable(Float64)` | — |
| 6 | `low` | `Nullable(Float64)` | — |
| 7 | `pre_close` | `Nullable(Float64)` | — |
| 8 | `change` | `Nullable(Float64)` | — |
| 9 | `pct_chg` | `Nullable(Float64)` | — |
| 10 | `vol` | `Nullable(Float64)` | — |
| 11 | `amount` | `Nullable(Float64)` | — |

> 本表列注释未登记。单位/口径以 `RULES.md` R7 为准，仍不确定时在结论中标注「单位未登记」。
