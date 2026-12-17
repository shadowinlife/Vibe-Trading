# stk_margin_secs

融资融券标的清单（盘前），判断标的是否具备两融资格

| 项 | 值 |
|---|---|
| 领域 | `margin` |
| 资产类别 | `stock` |
| 粒度 | 交易日-标的 |
| 主键 | `trade_date`, `ts_code` |
| 日期列 | `trade_date`（Date） |
| 数据水位 | 2026-12-16（落后 0 自然日） |
| 新鲜度 SLA | 1 天 |
| 权威行情表 | 否 |
| 可估值 | 否 |
| 状态 | ok |
| 行数 | 6,113,541 |
| 列数 | 4 |

## 相关表

[`stk_margin`](stk_margin.md)

## 列清单（4 列，有注释 4 列）

| # | 列 | 类型 | 注释 |
|---:|---|---|---|
| 1 | `trade_date` | `Date` | source=tushare margin_secs; desc=交易日期 |
| 2 | `ts_code` | `String` | source=tushare margin_secs; desc=标的代码 |
| 3 | `name` | `String` | source=tushare margin_secs; desc=标的名称 |
| 4 | `exchange` | `String` | source=tushare margin_secs; desc=交易所 |
