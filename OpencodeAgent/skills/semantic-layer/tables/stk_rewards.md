# stk_rewards

管理层薪酬与持股（reward 薪酬、hold_vol 持股）

| 项 | 值 |
|---|---|
| 领域 | `holder` |
| 资产类别 | `stock` |
| 粒度 | 标的-公告-激励对象 |
| 主键 | `ts_code`, `ann_date`, `name` |
| 日期列 | `ann_date`（String） ⚠ String，过滤需 `toDate()` |
| 数据水位 | 2026-12-09（落后 7 自然日） |
| 新鲜度 SLA | 30 天 |
| 权威行情表 | 否 |
| 可估值 | 否 |
| 状态 | ok |
| 行数 | 1,510,217 |
| 列数 | 7 |

## 注意事项

- ann_date 为 String；薪酬元（列注释未登记）；ts_code 驱动周日影子刷新

## 相关表

[`stk_managers`](stk_managers.md)

## 列清单（7 列，有注释 0 列）

| # | 列 | 类型 | 注释 |
|---:|---|---|---|
| 1 | `ts_code` | `String` | — |
| 2 | `ann_date` | `String` | — |
| 3 | `end_date` | `String` | — |
| 4 | `name` | `String` | — |
| 5 | `title` | `String` | — |
| 6 | `reward` | `Float64` | — |
| 7 | `hold_vol` | `Float64` | — |

> 本表列注释未登记。单位/口径以 `RULES.md` R7 为准，仍不确定时在结论中标注「单位未登记」。
