# stk_daily_basic

每日估值指标核心（pe/pe_ttm/pb/ps/ps_ttm/股息率/换手/市值），估值筛选首选

| 项 | 值 |
|---|---|
| 领域 | `market` |
| 资产类别 | `stock` |
| 粒度 | 标的-交易日 |
| 主键 | `ts_code`, `trade_date` |
| 日期列 | `trade_date`（Date） |
| 数据水位 | 2026-12-16（落后 0 自然日） |
| 新鲜度 SLA | 1 天 |
| 权威行情表 | 否 |
| 可估值 | 是 |
| 状态 | ok |
| 行数 | 14,626,944 |
| 列数 | 18 |

## 单位

| 列 | 单位 |
|---|---|
| `pe` | 比值 |
| `pe_ttm` | 比值 |
| `pb` | 比值 |
| `turnover_rate` | 百分比 |
| `dv_ratio` | 百分比 |
| `total_mv` | 万元 |
| `circ_mv` | 万元 |
| `total_share` | 万股 |
| `float_share` | 万股 |

## 注意事项

- 市值 total_mv/circ_mv 万元、股本万股；close 列注释 needs_review

## 相关表

[`stk_factor_pro`](stk_factor_pro.md), [`stk_adj_factor`](stk_adj_factor.md)

## 列清单（18 列，有注释 18 列）

| # | 列 | 类型 | 注释 |
|---:|---|---|---|
| 1 | `ts_code` | `String` | source=tushare daily_basic; desc=TS股票代码 |
| 2 | `trade_date` | `Date` | source=tushare daily_basic; desc=交易日期 |
| 3 | `close` | `Float64` | source=tushare daily_basic; desc=当日收盘价; needs_review=1 |
| 4 | `turnover_rate` | `Float64` | unit=percent (%); source=tushare daily_basic; desc=换手率（%） (成交量/无限售流通股数) |
| 5 | `turnover_rate_f` | `Float64` | unit=percent (%); source=tushare daily_basic; desc=换手率（%）（自由流通股）(成交量/自由流通股数) |
| 6 | `volume_ratio` | `Nullable(Float64)` | unit=ratio; source=tushare daily_basic; desc=量比 VOL/MA |
| 7 | `pe` | `Nullable(Float64)` | unit=ratio; source=tushare daily_basic; desc=市盈率（总市值/净利润， 亏损的PE为空） |
| 8 | `pe_ttm` | `Nullable(Float64)` | unit=ratio; source=tushare daily_basic; desc=市盈率（ 总市值/净利润TTM，亏损的PE为空） |
| 9 | `pb` | `Nullable(Float64)` | unit=ratio; source=tushare daily_basic; desc=市净率（总市值/(净资产-其他权益工具)） |
| 10 | `ps` | `Nullable(Float64)` | unit=ratio; source=tushare daily_basic; desc=市销率 (总市值/营业收入(最新年报)) |
| 11 | `ps_ttm` | `Nullable(Float64)` | unit=ratio; source=tushare daily_basic; desc=市销率（TTM）(总市值/营业收入TTM) |
| 12 | `dv_ratio` | `Nullable(Float64)` | unit=percent (%); source=tushare daily_basic; desc=股息率 （%），除息日发生在去年期间的派现 |
| 13 | `dv_ttm` | `Nullable(Float64)` | unit=percent (%); source=tushare daily_basic; desc=股息率（TTM）（%），除息日在近12个月且分红报告期在12个月以内的派现 |
| 14 | `total_share` | `Float64` | unit=万股; source=tushare daily_basic; desc=总股本 （万股） |
| 15 | `float_share` | `Float64` | unit=万股; source=tushare daily_basic; desc=流通股本 （万股） |
| 16 | `free_share` | `Float64` | unit=万股; source=tushare daily_basic; desc=自由流通股本 （万股） |
| 17 | `total_mv` | `Float64` | unit=万元 (ten-thousand CNY); source=tushare daily_basic; desc=总市值 （万元） |
| 18 | `circ_mv` | `Float64` | unit=万元 (ten-thousand CNY); source=tushare daily_basic; desc=流通市值（万元） |
