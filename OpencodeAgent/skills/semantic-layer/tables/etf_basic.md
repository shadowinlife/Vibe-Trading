# etf_basic

ETF 基本信息全量快照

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
| 行数 | 2,464 |
| 列数 | 14 |

## 注意事项

- mgt_fee 列注释 needs_review

## 相关表

[`etf_index`](etf_index.md), [`fund_daily`](fund_daily.md)

## 列清单（14 列，有注释 14 列）

| # | 列 | 类型 | 注释 |
|---:|---|---|---|
| 1 | `ts_code` | `String` | source=tushare etf_basic; desc=基金交易代码 |
| 2 | `csname` | `String` | source=tushare etf_basic; desc=ETF中文简称 |
| 3 | `extname` | `String` | source=tushare etf_basic; desc=ETF扩位简称(对应交易所简称) |
| 4 | `cname` | `String` | source=tushare etf_basic; desc=基金中文全称 |
| 5 | `index_code` | `String` | source=tushare etf_basic; desc=ETF基准指数代码 |
| 6 | `index_name` | `String` | source=tushare etf_basic; desc=ETF基准指数中文全称 |
| 7 | `setup_date` | `String` | source=tushare etf_basic; desc=设立日期（格式：YYYYMMDD） |
| 8 | `list_date` | `String` | source=tushare etf_basic; desc=上市日期（格式：YYYYMMDD） |
| 9 | `list_status` | `String` | source=tushare etf_basic; desc=存续状态（L上市 D退市 P待上市） |
| 10 | `exchange` | `String` | source=tushare etf_basic; desc=交易所（上交所SH 深交所SZ） |
| 11 | `mgr_name` | `String` | source=tushare etf_basic; desc=基金管理人简称 |
| 12 | `custod_name` | `String` | source=tushare etf_basic; desc=基金托管人名称 |
| 13 | `mgt_fee` | `Nullable(Float64)` | source=tushare etf_basic; desc=基金管理人收取的费用; needs_review=1 |
| 14 | `etf_type` | `String` | source=tushare etf_basic; desc=基金投资通道类型（境内、QDII） |
