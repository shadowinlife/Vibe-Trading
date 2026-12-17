# etf_share_size

ETF 份额规模（日度）

| 项 | 值 |
|---|---|
| 领域 | `fund` |
| 资产类别 | `fund` |
| 粒度 | 交易日-标的 |
| 主键 | `trade_date`, `ts_code` |
| 日期列 | `trade_date`（Date） |
| 数据水位 | 2026-12-15（落后 1 自然日） |
| 新鲜度 SLA | 1 天 |
| 权威行情表 | 否 |
| 可估值 | 否 |
| 状态 | ok |
| 行数 | 1,500,449 |
| 列数 | 6 |

## 单位

| 列 | 单位 |
|---|---|
| `total_share` | 万份 |
| `total_size` | 万元 |

## 注意事项

- total_size 单位是万元（comments.yaml 权威），不要误读为亿元；total_share 万份

## 相关表

[`fund_share`](fund_share.md), [`fund_daily`](fund_daily.md)

## 列清单（6 列，有注释 6 列）

| # | 列 | 类型 | 注释 |
|---:|---|---|---|
| 1 | `trade_date` | `Date` | source=tushare etf_share_size; desc=交易日期 |
| 2 | `ts_code` | `String` | source=tushare etf_share_size; desc=ETF代码 |
| 3 | `etf_name` | `String` | source=tushare etf_share_size; desc=基金名称 |
| 4 | `total_share` | `Float64` | unit=万份; source=tushare etf_share_size; desc=总份额（万份） |
| 5 | `total_size` | `Nullable(Float64)` | unit=万元 (ten-thousand CNY); source=tushare etf_share_size; desc=总规模（万元） |
| 6 | `exchange` | `String` | source=tushare etf_share_size; desc=交易所（SSE上交所 SZSE深交所 BSE北交所） |
