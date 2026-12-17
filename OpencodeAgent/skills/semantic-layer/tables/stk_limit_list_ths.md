# stk_limit_list_ths

涨跌停榜单（同花顺，limit_type 区分涨停/跌停/炸板）

| 项 | 值 |
|---|---|
| 领域 | `board` |
| 资产类别 | `stock` |
| 粒度 | 交易日-标的-类型 |
| 主键 | `trade_date`, `ts_code`, `limit_type` |
| 日期列 | `trade_date`（Date） |
| 数据水位 | 2026-12-16（落后 0 自然日） |
| 新鲜度 SLA | 1 天 |
| 权威行情表 | 否 |
| 可估值 | 否 |
| 状态 | ok |
| 行数 | 56,986 |
| 列数 | 18 |

## 单位

| 列 | 单位 |
|---|---|
| `price` | 元 |
| `pct_chg` | 百分比 |
| `turnover_rate` | 百分比 |
| `open_num` | 次 |

## 注意事项

- pk 含 limit_type；limit_order/limit_amount/free_float 等列注释 needs_review

## 相关表

[`stk_limit_list_d`](stk_limit_list_d.md), [`stk_limit_step`](stk_limit_step.md)

## 列清单（18 列，有注释 18 列）

| # | 列 | 类型 | 注释 |
|---:|---|---|---|
| 1 | `trade_date` | `Date` | source=tushare limit_list_ths; desc=交易日期 |
| 2 | `ts_code` | `String` | source=tushare limit_list_ths; desc=股票代码 |
| 3 | `name` | `String` | source=tushare limit_list_ths; desc=股票名称 |
| 4 | `price` | `Float64` | unit=yuan (CNY); source=tushare limit_list_ths; desc=收盘价(元) |
| 5 | `pct_chg` | `Float64` | unit=percent (%); source=tushare limit_list_ths; desc=涨跌幅% |
| 6 | `open_num` | `Nullable(Float64)` | unit=times; source=tushare limit_list_ths; desc=打开次数 |
| 7 | `lu_desc` | `String` | source=tushare limit_list_ths; desc=涨停原因 |
| 8 | `limit_type` | `String` | source=tushare limit_list_ths; desc=板单类别 |
| 9 | `tag` | `String` | source=tushare limit_list_ths; desc=涨停标签 |
| 10 | `status` | `String` | source=tushare limit_list_ths; desc=涨停状态（N连板、一字板） |
| 11 | `limit_order` | `Float64` | source=tushare limit_list_ths; desc=封单量(元\|个); needs_review=1 |
| 12 | `limit_amount` | `Float64` | source=tushare limit_list_ths; desc=封单额(元\|个); needs_review=1 |
| 13 | `turnover_rate` | `Float64` | unit=percent (%); source=tushare limit_list_ths; desc=换手率% |
| 14 | `free_float` | `Float64` | source=tushare limit_list_ths; desc=实际流通(元\|个); needs_review=1 |
| 15 | `lu_limit_order` | `String` | source=tushare limit_list_ths; desc=最大封单(元\|个); needs_review=1 |
| 16 | `limit_up_suc_rate` | `Nullable(Float64)` | source=tushare limit_list_ths; desc=近一年涨停封板率; needs_review=1 |
| 17 | `turnover` | `Float64` | source=tushare limit_list_ths; desc=成交额; needs_review=1 |
| 18 | `market_type` | `String` | source=tushare limit_list_ths; desc=股票类型：HS沪深主板、GEM创业板、STAR科创板 |
