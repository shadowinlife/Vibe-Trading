# stk_ggt_daily

港股通每日成交统计（南向资金日度汇总）

| 项 | 值 |
|---|---|
| 领域 | `moneyflow` |
| 资产类别 | `market` |
| 粒度 | 交易日 |
| 主键 | `trade_date` |
| 日期列 | `trade_date`（Date） |
| 数据水位 | 2026-12-15（落后 1 自然日） |
| 新鲜度 SLA | 1 天 |
| 权威行情表 | 否 |
| 可估值 | 否 |
| 状态 | ok |
| 行数 | 1,594 |
| 列数 | 5 |

## 注意事项

- 列注释全部 needs_review（无官方文档）；金额/数量单位未登记，引用前核实，不要默认

## 相关表

[`stk_ggt_top10`](stk_ggt_top10.md), [`stk_moneyflow_hsgt`](stk_moneyflow_hsgt.md)

## 列清单（5 列，有注释 5 列）

| # | 列 | 类型 | 注释 |
|---:|---|---|---|
| 1 | `trade_date` | `Date` | caliber=无官方文档, desc按列名推断; source=tushare ggt_daily; desc=交易日期; needs_review=1 |
| 2 | `buy_amount` | `Float64` | caliber=无官方文档, desc按列名推断; source=tushare ggt_daily; desc=买入成交金额; needs_review=1 |
| 3 | `buy_volume` | `Float64` | caliber=无官方文档, desc按列名推断; source=tushare ggt_daily; desc=买入成交数量; needs_review=1 |
| 4 | `sell_amount` | `Float64` | caliber=无官方文档, desc按列名推断; source=tushare ggt_daily; desc=卖出成交金额; needs_review=1 |
| 5 | `sell_volume` | `Float64` | caliber=无官方文档, desc按列名推断; source=tushare ggt_daily; desc=卖出成交数量; needs_review=1 |
