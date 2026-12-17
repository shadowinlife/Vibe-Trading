# stk_bak_daily

备用行情（daily 补充口径，含换手率/量比/活跃度等）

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
| 可估值 | 否 |
| 状态 | ok |
| 行数 | 8,274,203 |
| 列数 | 31 |

## 单位

| 列 | 单位 |
|---|---|
| `pct_chg` | 百分比 |
| `turn_over` | 百分比 |
| `vol_ratio` | 比值 |
| `pe` | 比值 |
| `total_share` | 亿股 |
| `float_share` | 亿股 |

## 注意事项

- 上游 pct_change 已映射为 pct_chg
- 价格/量/额/市值等多列注释 needs_review，单位未登记需核实

## 相关表

[`stk_daily`](stk_daily.md)

## 列清单（31 列，有注释 31 列）

| # | 列 | 类型 | 注释 |
|---:|---|---|---|
| 1 | `ts_code` | `String` | source=tushare bak_daily; desc=股票代码 |
| 2 | `trade_date` | `Date` | source=tushare bak_daily; desc=交易日期 |
| 3 | `name` | `String` | source=tushare bak_daily; desc=股票名称 |
| 4 | `pct_chg` | `Float64` | unit=percent (%); source=tushare bak_daily; desc=涨跌幅 |
| 5 | `close` | `Float64` | source=tushare bak_daily; desc=收盘价; needs_review=1 |
| 6 | `change` | `Float64` | source=tushare bak_daily; desc=涨跌额; needs_review=1 |
| 7 | `open` | `Float64` | source=tushare bak_daily; desc=开盘价; needs_review=1 |
| 8 | `high` | `Float64` | source=tushare bak_daily; desc=最高价; needs_review=1 |
| 9 | `low` | `Float64` | source=tushare bak_daily; desc=最低价; needs_review=1 |
| 10 | `pre_close` | `Float64` | source=tushare bak_daily; desc=昨收价; needs_review=1 |
| 11 | `vol_ratio` | `Float64` | unit=ratio; source=tushare bak_daily; desc=量比 |
| 12 | `turn_over` | `Float64` | unit=percent (%); source=tushare bak_daily; desc=换手率 |
| 13 | `swing` | `Float64` | unit=percent (%); source=tushare bak_daily; desc=振幅 |
| 14 | `vol` | `Float64` | source=tushare bak_daily; desc=成交量; needs_review=1 |
| 15 | `amount` | `Float64` | source=tushare bak_daily; desc=成交额; needs_review=1 |
| 16 | `selling` | `Float64` | unit=lots; source=tushare bak_daily; desc=内盘（主动卖，手） |
| 17 | `buying` | `Float64` | unit=lots; source=tushare bak_daily; desc=外盘（主动买， 手） |
| 18 | `total_share` | `Float64` | unit=亿股; source=tushare bak_daily; desc=总股本(亿) |
| 19 | `float_share` | `Float64` | unit=亿股; source=tushare bak_daily; desc=流通股本(亿) |
| 20 | `pe` | `Float64` | unit=ratio; source=tushare bak_daily; desc=市盈(动) |
| 21 | `industry` | `String` | source=tushare bak_daily; desc=所属行业 |
| 22 | `area` | `String` | source=tushare bak_daily; desc=所属地域 |
| 23 | `float_mv` | `Float64` | source=tushare bak_daily; desc=流通市值; needs_review=1 |
| 24 | `total_mv` | `Float64` | source=tushare bak_daily; desc=总市值; needs_review=1 |
| 25 | `avg_price` | `Float64` | source=tushare bak_daily; desc=平均价; needs_review=1 |
| 26 | `strength` | `Float64` | unit=percent (%); source=tushare bak_daily; desc=强弱度(%) |
| 27 | `activity` | `Float64` | unit=percent (%); source=tushare bak_daily; desc=活跃度(%) |
| 28 | `avg_turnover` | `Float64` | source=tushare bak_daily; desc=笔换手; needs_review=1 |
| 29 | `attack` | `Float64` | unit=percent (%); source=tushare bak_daily; desc=攻击波(%) |
| 30 | `interval_3` | `String` | unit=percent (%); source=tushare bak_daily; desc=近3月涨幅 |
| 31 | `interval_6` | `String` | unit=percent (%); source=tushare bak_daily; desc=近6月涨幅 |
