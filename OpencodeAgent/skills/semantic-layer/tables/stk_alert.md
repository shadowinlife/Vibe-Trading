# stk_alert

交易所重点提示证券（start_date 维度）

| 项 | 值 |
|---|---|
| 领域 | `holder` |
| 资产类别 | `stock` |
| 粒度 | 标的-提示期-类型 |
| 主键 | `ts_code`, `start_date`, `end_date`, `type` |
| 日期列 | `start_date`（Date） |
| 数据水位 | 2026-12-16（落后 0 自然日） |
| 新鲜度 SLA | 14 天 |
| 权威行情表 | 否 |
| 可估值 | 否 |
| 状态 | ok |
| 行数 | 374 |
| 列数 | 5 |

## 注意事项

- API 返回当日有效提示，引擎按 start_date 过滤入库；pk 含 end_date/type

## 相关表

[`stk_shock`](stk_shock.md), [`stk_high_shock`](stk_high_shock.md)

## 列清单（5 列，有注释 5 列）

| # | 列 | 类型 | 注释 |
|---:|---|---|---|
| 1 | `ts_code` | `String` | source=tushare stk_alert; desc=股票代码 |
| 2 | `name` | `String` | source=tushare stk_alert; desc=股票名称 |
| 3 | `start_date` | `Date` | source=tushare stk_alert; desc=交易所重点提示起始日期 |
| 4 | `end_date` | `String` | source=tushare stk_alert; desc=交易所重点提示参考截至日期 |
| 5 | `type` | `String` | source=tushare stk_alert; desc=提示类型 |
