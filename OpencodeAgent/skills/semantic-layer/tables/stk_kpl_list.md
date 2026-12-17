# stk_kpl_list

开盘啦榜单（题材/人气榜，含涨停/炸板/最后封板时间等）

| 项 | 值 |
|---|---|
| 领域 | `board` |
| 资产类别 | `stock` |
| 粒度 | 交易日-标的 |
| 主键 | `trade_date`, `ts_code` |
| 日期列 | `trade_date`（Date） |
| 数据水位 | 2026-12-16（落后 0 自然日） |
| 新鲜度 SLA | 1 天 |
| 权威行情表 | 否 |
| 可估值 | 否 |
| 状态 | ok |
| 行数 | 149,848 |
| 列数 | 24 |

## 注意事项

- 列注释未登记，单位按 Tushare kpl_list 口径；涨跌幅列名 pct_chg

## 相关表

[`stk_kpl_concept`](stk_kpl_concept.md), [`stk_limit_list_ths`](stk_limit_list_ths.md)

## 列清单（24 列，有注释 0 列）

| # | 列 | 类型 | 注释 |
|---:|---|---|---|
| 1 | `ts_code` | `String` | — |
| 2 | `name` | `String` | — |
| 3 | `trade_date` | `Date` | — |
| 4 | `lu_time` | `String` | — |
| 5 | `ld_time` | `String` | — |
| 6 | `open_time` | `String` | — |
| 7 | `last_time` | `String` | — |
| 8 | `lu_desc` | `String` | — |
| 9 | `tag` | `String` | — |
| 10 | `theme` | `String` | — |
| 11 | `net_change` | `Float64` | — |
| 12 | `bid_amount` | `String` | — |
| 13 | `status` | `String` | — |
| 14 | `bid_change` | `String` | — |
| 15 | `bid_turnover` | `String` | — |
| 16 | `lu_bid_vol` | `String` | — |
| 17 | `pct_chg` | `String` | — |
| 18 | `bid_pct_chg` | `String` | — |
| 19 | `rt_pct_chg` | `String` | — |
| 20 | `limit_order` | `Float64` | — |
| 21 | `amount` | `Float64` | — |
| 22 | `turnover_rate` | `Float64` | — |
| 23 | `free_float` | `Float64` | — |
| 24 | `lu_limit_order` | `Float64` | — |

> 本表列注释未登记。单位/口径以 `RULES.md` R7 为准，仍不确定时在结论中标注「单位未登记」。
