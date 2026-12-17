# stk_margin_sum

两融交易汇总（按交易所）

| 项 | 值 |
|---|---|
| 领域 | `margin` |
| 资产类别 | `market` |
| 粒度 | 交易日-交易所 |
| 主键 | `trade_date`, `exchange_id` |
| 日期列 | `trade_date`（Date） |
| 数据水位 | 2026-12-15（落后 1 自然日） |
| 新鲜度 SLA | 2 天 |
| 权威行情表 | 否 |
| 可估值 | 否 |
| 状态 | ok |
| 行数 | 9,048 |
| 列数 | 9 |

## 单位

| 列 | 单位 |
|---|---|
| `rzye` | 元 |
| `rzmre` | 元 |
| `rzrqye` | 元 |
| `rqyl` | 股 |

## 注意事项

- 列注释未登记，单位按 Tushare margin 口径（余额元/余量股）

## 相关表

[`stk_margin`](stk_margin.md), [`stk_margin_mkt_d`](stk_margin_mkt_d.md)

## 列清单（9 列，有注释 0 列）

| # | 列 | 类型 | 注释 |
|---:|---|---|---|
| 1 | `trade_date` | `Date` | — |
| 2 | `exchange_id` | `String` | — |
| 3 | `rzye` | `Float64` | — |
| 4 | `rzmre` | `Float64` | — |
| 5 | `rzche` | `Float64` | — |
| 6 | `rqye` | `Float64` | — |
| 7 | `rqmcl` | `Float64` | — |
| 8 | `rzrqye` | `Float64` | — |
| 9 | `rqyl` | `Float64` | — |

> 本表列注释未登记。单位/口径以 `RULES.md` R7 为准，仍不确定时在结论中标注「单位未登记」。
