# stk_weekly

周线行情，仅周末交易日有数据，平日为空属正常

| 项 | 值 |
|---|---|
| 领域 | `market` |
| 资产类别 | `stock` |
| 粒度 | 标的-周（周末交易日） |
| 主键 | `ts_code`, `trade_date` |
| 日期列 | `trade_date`（Date） |
| 数据水位 | 2026-12-11（落后 5 自然日） |
| 新鲜度 SLA | 5 天 |
| 权威行情表 | 否 |
| 可估值 | 否 |
| 状态 | ok |
| 行数 | 3,128,015 |
| 列数 | 11 |

## 单位

| 列 | 单位 |
|---|---|
| `pct_chg` | 原始小数 |

## 注意事项

- pct_chg 是原始小数（ratio），×100 才是百分比，与日线 pct_chg（百分值）不同
- 价格/量/额列注释 needs_review，单位未登记，按日线口径推断需核实

## 相关表

[`stk_daily`](stk_daily.md), [`stk_monthly`](stk_monthly.md)

## 列清单（11 列，有注释 11 列）

| # | 列 | 类型 | 注释 |
|---:|---|---|---|
| 1 | `ts_code` | `String` | source=tushare weekly; desc=股票代码 |
| 2 | `trade_date` | `Date` | source=tushare weekly; desc=交易日期 |
| 3 | `close` | `Float64` | source=tushare weekly; desc=周收盘价; needs_review=1 |
| 4 | `open` | `Float64` | source=tushare weekly; desc=周开盘价; needs_review=1 |
| 5 | `high` | `Float64` | source=tushare weekly; desc=周最高价; needs_review=1 |
| 6 | `low` | `Float64` | source=tushare weekly; desc=周最低价; needs_review=1 |
| 7 | `pre_close` | `Float64` | source=tushare weekly; desc=上一周收盘价; needs_review=1 |
| 8 | `change` | `Float64` | source=tushare weekly; desc=周涨跌额; needs_review=1 |
| 9 | `pct_chg` | `Float64` | unit=ratio; caliber=原始小数(×100得%), 复权请用通用行情接口, 2026-12-16 API实测; source=tushare weekly; desc=周涨跌幅(未复权) |
| 10 | `vol` | `Float64` | source=tushare weekly; desc=周成交量; needs_review=1 |
| 11 | `amount` | `Float64` | source=tushare weekly; desc=周成交额; needs_review=1 |
