# macro_sf_month

社融增量月度

| 项 | 值 |
|---|---|
| 领域 | `macro` |
| 资产类别 | `macro` |
| 粒度 | 月 |
| 主键 | `month` |
| 日期列 | —（快照/无日期列） |
| 数据水位 | — |
| 新鲜度 SLA | 40 天 |
| 权威行情表 | 否 |
| 可估值 | 否 |
| 状态 | 快照 |
| 行数 | 299 |
| 列数 | 4 |

## 单位

| 列 | 单位 |
|---|---|
| `inc_month` | 亿元 |
| `inc_cumval` | 亿元 |
| `stk_endval` | 万亿元 |

## 注意事项

- month 为月度键，无日期列；增量亿元、存量 stk_endval 万亿元（单位不同，注意）

## 相关表

[`macro_cn_m`](macro_cn_m.md)

## 列清单（4 列，有注释 4 列）

| # | 列 | 类型 | 注释 |
|---:|---|---|---|
| 1 | `month` | `String` | source=tushare sf_month; desc=月度 |
| 2 | `inc_month` | `Float64` | unit=亿元; source=tushare sf_month; desc=社融增量当月值（亿元） |
| 3 | `inc_cumval` | `Float64` | unit=亿元; source=tushare sf_month; desc=社融增量累计值（亿元） |
| 4 | `stk_endval` | `Nullable(Float64)` | unit=万亿元; source=tushare sf_month; desc=社融存量期末值（万亿元） |
