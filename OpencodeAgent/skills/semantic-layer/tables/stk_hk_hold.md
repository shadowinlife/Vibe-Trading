# stk_hk_hold

沪深股通持股（持股数量、占比）

| 项 | 值 |
|---|---|
| 领域 | `cross` |
| 资产类别 | `stock` |
| 粒度 | 标的-交易日 |
| 主键 | `ts_code`, `trade_date` |
| 日期列 | `trade_date`（Date） |
| 数据水位 | 2026-12-15（落后 1 自然日） |
| 新鲜度 SLA | 1 天 |
| 权威行情表 | 否 |
| 可估值 | 否 |
| 状态 | ok |
| 行数 | 6,087,183 |
| 列数 | 7 |

## 注意事项

- code 为交易所侧代码，ts_code 为标准代码；列注释未登记

## 相关表

[`stk_hm_list`](stk_hm_list.md), [`stk_ccass_hold`](stk_ccass_hold.md)

## 列清单（7 列，有注释 0 列）

| # | 列 | 类型 | 注释 |
|---:|---|---|---|
| 1 | `code` | `String` | — |
| 2 | `trade_date` | `Date` | — |
| 3 | `ts_code` | `String` | — |
| 4 | `name` | `String` | — |
| 5 | `vol` | `Int64` | — |
| 6 | `ratio` | `Float64` | — |
| 7 | `exchange` | `String` | — |

> 本表列注释未登记。单位/口径以 `RULES.md` R7 为准，仍不确定时在结论中标注「单位未登记」。
