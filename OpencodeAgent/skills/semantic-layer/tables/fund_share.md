# fund_share

基金份额规模（交易所基金日度）

| 项 | 值 |
|---|---|
| 领域 | `fund` |
| 资产类别 | `fund` |
| 粒度 | 标的-交易日 |
| 主键 | `ts_code`, `trade_date` |
| 日期列 | `trade_date`（Date） |
| 数据水位 | 2026-12-15（落后 1 自然日） |
| 新鲜度 SLA | 1 天 |
| 权威行情表 | 否 |
| 可估值 | 否 |
| 状态 | ok |
| 行数 | 1,657,737 |
| 列数 | 5 |

## 单位

| 列 | 单位 |
|---|---|
| `fd_share` | 万份 |

## 注意事项

- fund_type/market 列注释 needs_review

## 相关表

[`etf_share_size`](etf_share_size.md), [`fund_daily`](fund_daily.md)

## 列清单（5 列，有注释 5 列）

| # | 列 | 类型 | 注释 |
|---:|---|---|---|
| 1 | `ts_code` | `String` | source=tushare fund_share; desc=基金代码，支持多只基金同时提取，用逗号分隔 |
| 2 | `trade_date` | `Date` | source=tushare fund_share; desc=交易（变动）日期，格式YYYYMMDD |
| 3 | `fd_share` | `Float64` | unit=万份; source=tushare fund_share; desc=基金份额（万） |
| 4 | `fund_type` | `String` | source=tushare fund_share; desc=fund_type(文档描述缺失); needs_review=1 |
| 5 | `market` | `String` | source=tushare fund_share; desc=market(文档描述缺失); needs_review=1 |
