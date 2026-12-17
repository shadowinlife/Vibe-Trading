# idx_daily_info

沪深市场每日交易统计（按交易所，daily_info）

| 项 | 值 |
|---|---|
| 领域 | `index` |
| 资产类别 | `market` |
| 粒度 | 交易日-交易所 |
| 主键 | `trade_date`, `ts_code` |
| 日期列 | `trade_date`（Date） |
| 数据水位 | 2026-12-16（落后 0 自然日） |
| 新鲜度 SLA | 1 天 |
| 权威行情表 | 否 |
| 可估值 | 否 |
| 状态 | ok |
| 行数 | 25,943 |
| 列数 | 14 |

## 单位

| 列 | 单位 |
|---|---|
| `amount` | 亿元 |
| `total_mv` | 亿元 |
| `float_mv` | 亿元 |
| `vol` | 亿股 |
| `total_share` | 亿股 |
| `com_count` | 只 |
| `trans_count` | 万笔 |
| `pe` | 比值 |
| `tr` | 百分比 |

## 注意事项

- ts_code 为交易所/市场代码；成交额亿元、成交量亿股（与个股日线不同）

## 相关表

[`idx_sz_daily_info`](idx_sz_daily_info.md), [`trade_calendar`](trade_calendar.md)

## 列清单（14 列，有注释 14 列）

| # | 列 | 类型 | 注释 |
|---:|---|---|---|
| 1 | `trade_date` | `Date` | source=tushare daily_info; desc=交易日期 |
| 2 | `ts_code` | `String` | source=tushare daily_info; desc=市场代码 |
| 3 | `ts_name` | `String` | source=tushare daily_info; desc=市场名称 |
| 4 | `com_count` | `Int64` | unit=stocks; source=tushare daily_info; desc=挂牌数 |
| 5 | `total_share` | `Nullable(Float64)` | unit=亿股; source=tushare daily_info; desc=总股本（亿股） |
| 6 | `float_share` | `Nullable(Float64)` | unit=亿股; source=tushare daily_info; desc=流通股本（亿股） |
| 7 | `total_mv` | `Nullable(Float64)` | unit=亿元; source=tushare daily_info; desc=总市值（亿元） |
| 8 | `float_mv` | `Nullable(Float64)` | unit=亿元; source=tushare daily_info; desc=流通市值（亿元） |
| 9 | `amount` | `Float64` | unit=亿元; source=tushare daily_info; desc=交易金额（亿元） |
| 10 | `vol` | `Nullable(Float64)` | unit=亿股; source=tushare daily_info; desc=成交量（亿股） |
| 11 | `trans_count` | `String` | unit=万笔; source=tushare daily_info; desc=成交笔数（万笔） |
| 12 | `pe` | `Nullable(Float64)` | unit=ratio; source=tushare daily_info; desc=平均市盈率 |
| 13 | `tr` | `Nullable(Float64)` | unit=percent (%); source=tushare daily_info; desc=换手率（％），注：深交所暂无此列 |
| 14 | `exchange` | `String` | source=tushare daily_info; desc=交易所（SH上交所 SZ深交所） |
