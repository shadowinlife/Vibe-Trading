# idx_ths_daily

同花顺概念板块行情（点位/成交额）

| 项 | 值 |
|---|---|
| 领域 | `sector` |
| 资产类别 | `board` |
| 粒度 | 板块-交易日 |
| 主键 | `ts_code`, `trade_date` |
| 日期列 | `trade_date`（Date） |
| 数据水位 | 2026-12-16（落后 0 自然日） |
| 新鲜度 SLA | 1 天 |
| 权威行情表 | 否 |
| 可估值 | 否 |
| 状态 | ok |
| 行数 | 2,886,031 |
| 列数 | 12 |

## 单位

| 列 | 单位 |
|---|---|
| `pct_chg` | 百分比 |
| `turnover_rate` | 百分比 |
| `vol` | 手 |

## 注意事项

- 点位列为无量纲指数点；avg_price 列注释 needs_review

## 相关表

[`idx_ths_classify`](idx_ths_classify.md), [`idx_ths_member`](idx_ths_member.md)

## 列清单（12 列，有注释 12 列）

| # | 列 | 类型 | 注释 |
|---:|---|---|---|
| 1 | `ts_code` | `String` | source=tushare ths_daily; desc=TS指数代码 |
| 2 | `trade_date` | `Date` | source=tushare ths_daily; desc=交易日 |
| 3 | `open` | `Float64` | unit=dimensionless; source=tushare ths_daily; desc=开盘点位 |
| 4 | `high` | `Float64` | unit=dimensionless; source=tushare ths_daily; desc=最高点位 |
| 5 | `low` | `Float64` | unit=dimensionless; source=tushare ths_daily; desc=最低点位 |
| 6 | `close` | `Float64` | unit=dimensionless; source=tushare ths_daily; desc=收盘点位 |
| 7 | `pre_close` | `Float64` | unit=dimensionless; source=tushare ths_daily; desc=昨日收盘点 |
| 8 | `avg_price` | `Float64` | source=tushare ths_daily; desc=平均价; needs_review=1 |
| 9 | `change` | `Float64` | unit=dimensionless; source=tushare ths_daily; desc=涨跌点位 |
| 10 | `pct_chg` | `Float64` | unit=percent (%); source=tushare ths_daily; desc=涨跌幅 |
| 11 | `vol` | `Float64` | unit=lots; source=tushare ths_daily; desc=成交量（手） |
| 12 | `turnover_rate` | `Float64` | unit=percent (%); source=tushare ths_daily; desc=换手率（%） |
