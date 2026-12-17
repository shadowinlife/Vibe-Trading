# cb_basic

可转债基础信息快照（票息/转股价条款），cb_rating/cb_top10_holders 的 universe

| 项 | 值 |
|---|---|
| 领域 | `cb` |
| 资产类别 | `cb` |
| 粒度 | 全量快照 |
| 主键 | `ts_code` |
| 日期列 | —（快照/无日期列） |
| 数据水位 | — |
| 新鲜度 SLA | 30 天 |
| 权威行情表 | 否 |
| 可估值 | 否 |
| 状态 | 快照 |
| 行数 | 1,183 |
| 列数 | 27 |

## 单位

| 列 | 单位 |
|---|---|
| `coupon_rate` | 百分比 |
| `add_rate` | 百分比 |
| `issue_size` | 元 |
| `remain_size` | 元 |
| `pay_per_year` | 次 |

## 注意事项

- par/issue_price/first_conv_price/conv_price 列注释 needs_review，单位未登记需核实

## 相关表

[`cb_daily`](cb_daily.md), [`cb_rating`](cb_rating.md)

## 列清单（27 列，有注释 27 列）

| # | 列 | 类型 | 注释 |
|---:|---|---|---|
| 1 | `ts_code` | `String` | source=tushare cb_basic; desc=转债代码 |
| 2 | `bond_full_name` | `String` | source=tushare cb_basic; desc=转债名称 |
| 3 | `bond_short_name` | `String` | source=tushare cb_basic; desc=转债简称 |
| 4 | `cb_type` | `String` | source=tushare cb_basic; desc=转债类型: CB-可转债,EB-可交换债 |
| 5 | `cb_code` | `String` | source=tushare cb_basic; desc=转股申报代码 |
| 6 | `stk_code` | `String` | source=tushare cb_basic; desc=正股代码 |
| 7 | `stk_short_name` | `String` | source=tushare cb_basic; desc=正股简称 |
| 8 | `maturity` | `Float64` | source=tushare cb_basic; desc=发行期限（年） |
| 9 | `par` | `Float64` | source=tushare cb_basic; desc=面值; needs_review=1 |
| 10 | `issue_price` | `Float64` | source=tushare cb_basic; desc=发行价格; needs_review=1 |
| 11 | `issue_size` | `Float64` | unit=yuan (CNY); source=tushare cb_basic; desc=发行总额（元） |
| 12 | `remain_size` | `Nullable(Float64)` | unit=yuan (CNY); source=tushare cb_basic; desc=债券余额（元） |
| 13 | `value_date` | `String` | source=tushare cb_basic; desc=起息日期 |
| 14 | `maturity_date` | `String` | source=tushare cb_basic; desc=到期日期 |
| 15 | `rate_type` | `String` | source=tushare cb_basic; desc=利率类型 |
| 16 | `coupon_rate` | `Nullable(Float64)` | unit=percent (%); source=tushare cb_basic; desc=票面利率（%） |
| 17 | `add_rate` | `Nullable(Float64)` | unit=percent (%); source=tushare cb_basic; desc=补偿利率（%） |
| 18 | `pay_per_year` | `Int64` | unit=times; source=tushare cb_basic; desc=年付息次数 |
| 19 | `list_date` | `String` | source=tushare cb_basic; desc=上市日期 |
| 20 | `delist_date` | `String` | source=tushare cb_basic; desc=摘牌日 |
| 21 | `exchange` | `String` | source=tushare cb_basic; desc=上市交易所 |
| 22 | `conv_start_date` | `String` | source=tushare cb_basic; desc=转股起始日 |
| 23 | `conv_end_date` | `String` | source=tushare cb_basic; desc=转股截止日 |
| 24 | `conv_stop_date` | `String` | source=tushare cb_basic; desc=停止转股日(提前到期) |
| 25 | `first_conv_price` | `Nullable(Float64)` | source=tushare cb_basic; desc=初始转股价; needs_review=1 |
| 26 | `conv_price` | `Nullable(Float64)` | source=tushare cb_basic; desc=最新转股价; needs_review=1 |
| 27 | `rate_clause` | `String` | source=tushare cb_basic; desc=利率说明 |
