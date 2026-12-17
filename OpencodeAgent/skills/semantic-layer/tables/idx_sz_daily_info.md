# idx_sz_daily_info

深圳市场每日交易情况（sz_daily_info）

| 项 | 值 |
|---|---|
| 领域 | `index` |
| 资产类别 | `market` |
| 粒度 | 交易日-市场 |
| 主键 | `trade_date`, `ts_code` |
| 日期列 | `trade_date`（Date） |
| 数据水位 | 2026-12-16（落后 0 自然日） |
| 新鲜度 SLA | 1 天 |
| 权威行情表 | 否 |
| 可估值 | 否 |
| 状态 | ok |
| 行数 | 23,687 |
| 列数 | 9 |

## 注意事项

- amount/vol/total_mv/float_mv 等多列注释 needs_review，单位未登记，引用前核实

## 相关表

[`idx_daily_info`](idx_daily_info.md)

## 列清单（9 列，有注释 9 列）

| # | 列 | 类型 | 注释 |
|---:|---|---|---|
| 1 | `trade_date` | `Date` | source=tushare sz_daily_info; desc=trade_date(文档描述缺失); needs_review=1 |
| 2 | `ts_code` | `String` | source=tushare sz_daily_info; desc=市场类型 |
| 3 | `count` | `Int64` | unit=stocks; source=tushare sz_daily_info; desc=股票个数 |
| 4 | `amount` | `Float64` | source=tushare sz_daily_info; desc=成交金额; needs_review=1 |
| 5 | `vol` | `String` | source=tushare sz_daily_info; desc=成交量; needs_review=1 |
| 6 | `total_share` | `String` | source=tushare sz_daily_info; desc=总股本; needs_review=1 |
| 7 | `total_mv` | `Nullable(Float64)` | source=tushare sz_daily_info; desc=总市值; needs_review=1 |
| 8 | `float_share` | `String` | source=tushare sz_daily_info; desc=流通股票; needs_review=1 |
| 9 | `float_mv` | `Nullable(Float64)` | source=tushare sz_daily_info; desc=流通市值; needs_review=1 |
