# idx_tdx_daily

通达信板块行情（2026 年新接口，20260601 起有数据）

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
| 行数 | 83,791 |
| 列数 | 38 |

## 单位

| 列 | 单位 |
|---|---|
| `pct_chg` | 百分比 |
| `vol` | 手 |
| `amount` | 万元 |
| `float_mv` | 亿元 |
| `total_share` | 亿股 |
| `pe` | 比值 |
| `pb` | 比值 |

## 注意事项

- amount 万元、市值亿元（与 idx_daily_info 的亿元成交额不同）；bm_net 列注释 needs_review

## 相关表

[`idx_tdx_classify`](idx_tdx_classify.md), [`idx_tdx_member`](idx_tdx_member.md)

## 列清单（38 列，有注释 38 列）

| # | 列 | 类型 | 注释 |
|---:|---|---|---|
| 1 | `ts_code` | `String` | source=tushare tdx_daily; desc=板块代码 |
| 2 | `trade_date` | `Date` | source=tushare tdx_daily; desc=交易日期 |
| 3 | `close` | `Float64` | unit=dimensionless; source=tushare tdx_daily; desc=收盘点位 |
| 4 | `open` | `Nullable(Float64)` | unit=dimensionless; source=tushare tdx_daily; desc=开盘点位 |
| 5 | `high` | `Nullable(Float64)` | unit=dimensionless; source=tushare tdx_daily; desc=最高点位 |
| 6 | `low` | `Nullable(Float64)` | unit=dimensionless; source=tushare tdx_daily; desc=最低点位 |
| 7 | `pre_close` | `Float64` | unit=dimensionless; source=tushare tdx_daily; desc=昨日收盘点 |
| 8 | `change` | `Nullable(Float64)` | unit=dimensionless; source=tushare tdx_daily; desc=涨跌点位 |
| 9 | `pct_chg` | `Nullable(Float64)` | unit=percent (%); source=tushare tdx_daily; desc=涨跌幅% |
| 10 | `vol` | `Float64` | unit=lots; source=tushare tdx_daily; desc=成交量（手） |
| 11 | `amount` | `Float64` | unit=万元 (ten-thousand CNY); caliber=对于期货指数该字段存储持仓量; source=tushare tdx_daily; desc=成交额（万元）, 对于期货指数，该字段存储持仓量 |
| 12 | `rise` | `String` | unit=percent (%); source=tushare tdx_daily; desc=收盘涨速% |
| 13 | `vol_ratio` | `Float64` | unit=ratio; source=tushare tdx_daily; desc=量比 |
| 14 | `turnover_rate` | `Nullable(Float64)` | unit=percent (%); source=tushare tdx_daily; desc=换手% |
| 15 | `swing` | `Float64` | unit=percent (%); source=tushare tdx_daily; desc=振幅% |
| 16 | `up_num` | `Nullable(Float64)` | unit=stocks; source=tushare tdx_daily; desc=上涨家数 |
| 17 | `down_num` | `Nullable(Float64)` | unit=stocks; source=tushare tdx_daily; desc=下跌家数 |
| 18 | `limit_up_num` | `Int64` | unit=stocks; source=tushare tdx_daily; desc=涨停家数 |
| 19 | `limit_down_num` | `Int64` | unit=stocks; source=tushare tdx_daily; desc=跌停家数 |
| 20 | `lu_days` | `Int64` | unit=days; source=tushare tdx_daily; desc=连涨天数 |
| 21 | `3day` | `Float64` | unit=percent (%); source=tushare tdx_daily; desc=3日涨幅% |
| 22 | `5day` | `Float64` | unit=percent (%); source=tushare tdx_daily; desc=5日涨幅% |
| 23 | `10day` | `Float64` | unit=percent (%); source=tushare tdx_daily; desc=10日涨幅% |
| 24 | `20day` | `Float64` | unit=percent (%); source=tushare tdx_daily; desc=20日涨幅% |
| 25 | `60day` | `Float64` | unit=percent (%); source=tushare tdx_daily; desc=60日涨幅% |
| 26 | `mtd` | `Float64` | unit=percent (%); source=tushare tdx_daily; desc=月初至今% |
| 27 | `ytd` | `Float64` | unit=percent (%); source=tushare tdx_daily; desc=年初至今% |
| 28 | `1year` | `Float64` | unit=percent (%); source=tushare tdx_daily; desc=一年涨幅% |
| 29 | `pe` | `String` | unit=ratio; source=tushare tdx_daily; desc=市盈率 |
| 30 | `pb` | `String` | unit=ratio; source=tushare tdx_daily; desc=市净率 |
| 31 | `float_mv` | `Nullable(Float64)` | unit=亿元; source=tushare tdx_daily; desc=流通市值(亿) |
| 32 | `ab_total_mv` | `Nullable(Float64)` | unit=亿元; source=tushare tdx_daily; desc=AB股总市值（亿） |
| 33 | `float_share` | `Nullable(Float64)` | unit=亿股; source=tushare tdx_daily; desc=流通股(亿) |
| 34 | `total_share` | `Nullable(Float64)` | unit=亿股; source=tushare tdx_daily; desc=总股本(亿) |
| 35 | `bm_buy_net` | `Nullable(Float64)` | unit=yuan (CNY); source=tushare tdx_daily; desc=主买净额(元) |
| 36 | `bm_buy_ratio` | `Nullable(Float64)` | unit=percent (%); source=tushare tdx_daily; desc=主买占比% |
| 37 | `bm_net` | `Nullable(Float64)` | source=tushare tdx_daily; desc=主力净额; needs_review=1 |
| 38 | `bm_ratio` | `Nullable(Float64)` | unit=percent (%); source=tushare tdx_daily; desc=主力占比% |
