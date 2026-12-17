# macro_slb_len

转融资交易汇总（历史数据，已停更转 seed）

| 项 | 值 |
|---|---|
| 领域 | `macro` |
| 资产类别 | `macro` |
| 粒度 | 交易日 |
| 主键 | `trade_date` |
| 日期列 | `trade_date`（Date） |
| 数据水位 | 2025-07-25（落后 509 自然日） |
| 新鲜度 SLA | 365 天 |
| 权威行情表 | 否 |
| 可估值 | 否 |
| 状态 | ⚠ 停更 |
| 行数 | 2,811 |
| 列数 | 6 |

## 单位

| 列 | 单位 |
|---|---|
| `ob` | 亿元 |
| `auc_amount` | 亿元 |
| `repo_amount` | 亿元 |
| `repay_amount` | 亿元 |
| `cb` | 亿元 |

## 注意事项

- 上游停更于 2025-07-25，一次性历史导入后转 seed，不再日更；水位永久停在 2025-07-25，不是同步失败（见 R10）

## 相关表

[`macro_shibor`](macro_shibor.md)

## 列清单（6 列，有注释 6 列）

| # | 列 | 类型 | 注释 |
|---:|---|---|---|
| 1 | `trade_date` | `Date` | source=tushare slb_len; desc=交易日期 |
| 2 | `ob` | `Float64` | unit=亿元; source=tushare slb_len; desc=期初余额(亿元) |
| 3 | `auc_amount` | `Nullable(Float64)` | unit=亿元; source=tushare slb_len; desc=竞价成交金额(亿元) |
| 4 | `repo_amount` | `Nullable(Float64)` | unit=亿元; source=tushare slb_len; desc=再借成交金额(亿元) |
| 5 | `repay_amount` | `Nullable(Float64)` | unit=亿元; source=tushare slb_len; desc=偿还金额(亿元) |
| 6 | `cb` | `Float64` | unit=亿元; source=tushare slb_len; desc=期末余额(亿元) |
