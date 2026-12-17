# fund_info

公募基金基础信息（fund_basic market=E 全量快照，名称/管理人/类型/基准）

| 项 | 值 |
|---|---|
| 领域 | `fund` |
| 资产类别 | `fund` |
| 粒度 | 全量快照 |
| 主键 | `ts_code` |
| 日期列 | —（快照/无日期列） |
| 数据水位 | — |
| 新鲜度 SLA | 30 天 |
| 权威行情表 | 否 |
| 可估值 | 否 |
| 状态 | 快照 |
| 行数 | 3,066 |
| 列数 | 25 |

## 相关表

[`fund_daily`](fund_daily.md), [`fund_nav`](fund_nav.md)

## 列清单（25 列，有注释 0 列）

| # | 列 | 类型 | 注释 |
|---:|---|---|---|
| 1 | `ts_code` | `String` | — |
| 2 | `name` | `String` | — |
| 3 | `management` | `String` | — |
| 4 | `custodian` | `String` | — |
| 5 | `fund_type` | `String` | — |
| 6 | `found_date` | `String` | — |
| 7 | `due_date` | `String` | — |
| 8 | `list_date` | `String` | — |
| 9 | `issue_date` | `String` | — |
| 10 | `delist_date` | `String` | — |
| 11 | `issue_amount` | `Float64` | — |
| 12 | `m_fee` | `Float64` | — |
| 13 | `c_fee` | `Float64` | — |
| 14 | `duration_year` | `Float64` | — |
| 15 | `p_value` | `Float64` | — |
| 16 | `min_amount` | `Float64` | — |
| 17 | `exp_return` | `String` | — |
| 18 | `benchmark` | `String` | — |
| 19 | `status` | `String` | — |
| 20 | `invest_type` | `String` | — |
| 21 | `type` | `String` | — |
| 22 | `trustee` | `String` | — |
| 23 | `purc_startdate` | `String` | — |
| 24 | `redm_startdate` | `String` | — |
| 25 | `market` | `String` | — |

> 本表列注释未登记。单位/口径以 `RULES.md` R7 为准，仍不确定时在结论中标注「单位未登记」。
