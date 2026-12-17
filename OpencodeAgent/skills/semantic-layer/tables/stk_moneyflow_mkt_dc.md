# stk_moneyflow_mkt_dc

大盘资金流向（东财，全市场主力/超大/大/中/小单净额）

| 项 | 值 |
|---|---|
| 领域 | `moneyflow` |
| 资产类别 | `market` |
| 粒度 | 交易日 |
| 主键 | `trade_date` |
| 日期列 | `trade_date`（Date） |
| 数据水位 | 2026-12-16（落后 0 自然日） |
| 新鲜度 SLA | 1 天 |
| 权威行情表 | 否 |
| 可估值 | 否 |
| 状态 | ok |
| 行数 | 539 |
| 列数 | 15 |

## 注意事项

- 沪深两市涨跌幅列名为 pct_change_sh / pct_change_sz（不是 pct_chg）
- 本表 comments.yaml 未覆盖，金额单位未登记，引用前核实列注释（needs_review）

## 相关表

[`stk_moneyflow_dc`](stk_moneyflow_dc.md)

## 列清单（15 列，有注释 0 列）

| # | 列 | 类型 | 注释 |
|---:|---|---|---|
| 1 | `trade_date` | `Date` | — |
| 2 | `close_sh` | `Float64` | — |
| 3 | `pct_change_sh` | `Float64` | — |
| 4 | `close_sz` | `Float64` | — |
| 5 | `pct_change_sz` | `Float64` | — |
| 6 | `net_amount` | `Float64` | — |
| 7 | `net_amount_rate` | `Float64` | — |
| 8 | `buy_elg_amount` | `Float64` | — |
| 9 | `buy_elg_amount_rate` | `Float64` | — |
| 10 | `buy_lg_amount` | `Float64` | — |
| 11 | `buy_lg_amount_rate` | `Float64` | — |
| 12 | `buy_md_amount` | `Float64` | — |
| 13 | `buy_md_amount_rate` | `Float64` | — |
| 14 | `buy_sm_amount` | `Float64` | — |
| 15 | `buy_sm_amount_rate` | `Float64` | — |

> 本表列注释未登记。单位/口径以 `RULES.md` R7 为准，仍不确定时在结论中标注「单位未登记」。
