# stk_limit_step

涨停连板天梯（nums = 连板数）

| 项 | 值 |
|---|---|
| 领域 | `board` |
| 资产类别 | `stock` |
| 粒度 | 交易日-标的 |
| 主键 | `trade_date`, `ts_code` |
| 日期列 | `trade_date`（Date） |
| 数据水位 | 2026-12-16（落后 0 自然日） |
| 新鲜度 SLA | 1 天 |
| 权威行情表 | 否 |
| 可估值 | 否 |
| 状态 | ok |
| 行数 | 14,274 |
| 列数 | 4 |

## 单位

| 列 | 单位 |
|---|---|
| `nums` | 次 |

## 相关表

[`stk_limit_list_ths`](stk_limit_list_ths.md), [`stk_limit_cpt_list`](stk_limit_cpt_list.md)

## 列清单（4 列，有注释 4 列）

| # | 列 | 类型 | 注释 |
|---:|---|---|---|
| 1 | `ts_code` | `String` | source=tushare limit_step; desc=代码 |
| 2 | `name` | `String` | source=tushare limit_step; desc=名称 |
| 3 | `trade_date` | `Date` | source=tushare limit_step; desc=交易日期 |
| 4 | `nums` | `String` | unit=times; source=tushare limit_step; desc=连板次数 |
