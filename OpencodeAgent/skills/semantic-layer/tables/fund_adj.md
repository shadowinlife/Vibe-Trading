# fund_adj

基金/ETF 复权因子

| 项 | 值 |
|---|---|
| 领域 | `fund` |
| 资产类别 | `fund` |
| 粒度 | 标的-交易日 |
| 主键 | `ts_code`, `trade_date` |
| 日期列 | `trade_date`（Date） |
| 数据水位 | 2026-12-16（落后 0 自然日） |
| 新鲜度 SLA | 1 天 |
| 权威行情表 | 否 |
| 可估值 | 否 |
| 状态 | ok |
| 行数 | 2,254,991 |
| 列数 | 3 |

## 单位

| 列 | 单位 |
|---|---|
| `adj_factor` | 无量纲 |

## 相关表

[`fund_daily`](fund_daily.md), [`stk_adj_factor`](stk_adj_factor.md)

## 列清单（3 列，有注释 3 列）

| # | 列 | 类型 | 注释 |
|---:|---|---|---|
| 1 | `ts_code` | `String` | source=tushare fund_adj; desc=ts基金代码 |
| 2 | `trade_date` | `Date` | source=tushare fund_adj; desc=交易日期 |
| 3 | `adj_factor` | `Float64` | unit=dimensionless; source=tushare fund_adj; desc=复权因子 |
