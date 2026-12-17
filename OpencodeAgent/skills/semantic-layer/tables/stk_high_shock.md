# stk_high_shock

个股严重异常波动（2026-12 新接口，稀疏事件）

| 项 | 值 |
|---|---|
| 领域 | `holder` |
| 资产类别 | `stock` |
| 粒度 | 标的-交易日-原因 |
| 主键 | `ts_code`, `trade_date`, `reason` |
| 日期列 | `trade_date`（Date） |
| 数据水位 | 2026-12-15（落后 1 自然日） |
| 新鲜度 SLA | 30 天 |
| 权威行情表 | 否 |
| 可估值 | 否 |
| 状态 | ok |
| 行数 | 10 |
| 列数 | 6 |

## 注意事项

- 20261201 起有数据；pk 含 reason；事件型，行数极少属正常

## 相关表

[`stk_shock`](stk_shock.md), [`stk_alert`](stk_alert.md)

## 列清单（6 列，有注释 6 列）

| # | 列 | 类型 | 注释 |
|---:|---|---|---|
| 1 | `ts_code` | `String` | source=tushare stk_high_shock; desc=股票代码 |
| 2 | `trade_date` | `Date` | source=tushare stk_high_shock; desc=公告日期 |
| 3 | `name` | `String` | source=tushare stk_high_shock; desc=股票名称 |
| 4 | `trade_market` | `String` | source=tushare stk_high_shock; desc=交易所 |
| 5 | `reason` | `String` | source=tushare stk_high_shock; desc=异常说明 |
| 6 | `period` | `String` | source=tushare stk_high_shock; desc=异常期间 |
