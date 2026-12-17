# idx_global

国际主要指数行情（index_global）

| 项 | 值 |
|---|---|
| 领域 | `index` |
| 资产类别 | `index` |
| 粒度 | 标的-交易日 |
| 主键 | `ts_code`, `trade_date` |
| 日期列 | `trade_date`（Date） |
| 数据水位 | 2026-12-16（落后 0 自然日） |
| 新鲜度 SLA | 1 天 |
| 权威行情表 | 否 |
| 可估值 | 否 |
| 状态 | ok |
| 行数 | 34,322 |
| 列数 | 11 |

## 单位

| 列 | 单位 |
|---|---|
| `pct_chg` | 百分比 |
| `swing` | 百分比 |

## 注意事项

- 点位列为无量纲指数点；vol 列注释 needs_review

## 相关表

[`idx_factor_pro`](idx_factor_pro.md)

## 列清单（11 列，有注释 11 列）

| # | 列 | 类型 | 注释 |
|---:|---|---|---|
| 1 | `ts_code` | `String` | source=tushare index_global; desc=TS指数代码 |
| 2 | `trade_date` | `Date` | source=tushare index_global; desc=交易日 |
| 3 | `open` | `Nullable(Float64)` | unit=dimensionless; source=tushare index_global; desc=开盘点位 |
| 4 | `close` | `Float64` | unit=dimensionless; source=tushare index_global; desc=收盘点位 |
| 5 | `high` | `Nullable(Float64)` | unit=dimensionless; source=tushare index_global; desc=最高点位 |
| 6 | `low` | `Nullable(Float64)` | unit=dimensionless; source=tushare index_global; desc=最低点位 |
| 7 | `pre_close` | `Float64` | unit=dimensionless; source=tushare index_global; desc=昨日收盘点 |
| 8 | `change` | `Float64` | unit=dimensionless; source=tushare index_global; desc=涨跌点位 |
| 9 | `pct_chg` | `Float64` | unit=percent (%); source=tushare index_global; desc=涨跌幅 |
| 10 | `swing` | `Nullable(Float64)` | unit=percent (%); source=tushare index_global; desc=振幅 |
| 11 | `vol` | `Nullable(Float64)` | source=tushare index_global; desc=成交量 （大部分无此项数据）; needs_review=1 |
