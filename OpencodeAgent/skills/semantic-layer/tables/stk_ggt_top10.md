# stk_ggt_top10

港股通十大成交股（南向活跃股）

| 项 | 值 |
|---|---|
| 领域 | `moneyflow` |
| 资产类别 | `stock` |
| 粒度 | 交易日-标的-市场-排名 |
| 主键 | `trade_date`, `ts_code`, `market_type`, `rank` |
| 日期列 | `trade_date`（Date） |
| 数据水位 | 2026-12-16（落后 0 自然日） |
| 新鲜度 SLA | 1 天 |
| 权威行情表 | 否 |
| 可估值 | 否 |
| 状态 | ok |
| 行数 | 46,020 |
| 列数 | 17 |

## 单位

| 列 | 单位 |
|---|---|
| `amount` | 元 |
| `net_amount` | 元 |

## 注意事项

- 涨跌幅列名是 p_change（不是 pct_chg）
- 列注释全部 needs_review（无官方文档，按列名推断）；金额单位按同步规格为元，引用前核实

## 相关表

[`stk_hsgt_top10`](stk_hsgt_top10.md), [`stk_ggt_daily`](stk_ggt_daily.md)

## 列清单（17 列，有注释 17 列）

| # | 列 | 类型 | 注释 |
|---:|---|---|---|
| 1 | `trade_date` | `Date` | caliber=无官方文档, desc按列名推断; source=tushare ggt_top10; desc=交易日期; needs_review=1 |
| 2 | `ts_code` | `String` | caliber=无官方文档, desc按列名推断; source=tushare ggt_top10; desc=股票代码; needs_review=1 |
| 3 | `name` | `String` | caliber=无官方文档, desc按列名推断; source=tushare ggt_top10; desc=股票名称; needs_review=1 |
| 4 | `close` | `Float64` | caliber=无官方文档, desc按列名推断; source=tushare ggt_top10; desc=收盘价; needs_review=1 |
| 5 | `p_change` | `Float64` | caliber=无官方文档, desc按列名推断; source=tushare ggt_top10; desc=涨跌幅; needs_review=1 |
| 6 | `rank` | `Int64` | caliber=无官方文档, desc按列名推断; source=tushare ggt_top10; desc=资金排名; needs_review=1 |
| 7 | `market_type` | `Int64` | caliber=无官方文档, desc按列名推断; source=tushare ggt_top10; desc=市场类型(港股通上海/深圳); needs_review=1 |
| 8 | `amount` | `String` | caliber=无官方文档, desc按列名推断; source=tushare ggt_top10; desc=成交金额; needs_review=1 |
| 9 | `net_amount` | `String` | caliber=无官方文档, desc按列名推断; source=tushare ggt_top10; desc=净成交金额; needs_review=1 |
| 10 | `sh_amount` | `Nullable(Float64)` | caliber=无官方文档, desc按列名推断; source=tushare ggt_top10; desc=港股通(上海)成交金额; needs_review=1 |
| 11 | `sh_net_amount` | `Nullable(Float64)` | caliber=无官方文档, desc按列名推断; source=tushare ggt_top10; desc=港股通(上海)净成交金额; needs_review=1 |
| 12 | `sh_buy` | `Nullable(Float64)` | caliber=无官方文档, desc按列名推断; source=tushare ggt_top10; desc=港股通(上海)买入金额; needs_review=1 |
| 13 | `sh_sell` | `Nullable(Float64)` | caliber=无官方文档, desc按列名推断; source=tushare ggt_top10; desc=港股通(上海)卖出金额; needs_review=1 |
| 14 | `sz_amount` | `Nullable(Float64)` | caliber=无官方文档, desc按列名推断; source=tushare ggt_top10; desc=港股通(深圳)成交金额; needs_review=1 |
| 15 | `sz_net_amount` | `Nullable(Float64)` | caliber=无官方文档, desc按列名推断; source=tushare ggt_top10; desc=港股通(深圳)净成交金额; needs_review=1 |
| 16 | `sz_buy` | `Nullable(Float64)` | caliber=无官方文档, desc按列名推断; source=tushare ggt_top10; desc=港股通(深圳)买入金额; needs_review=1 |
| 17 | `sz_sell` | `Nullable(Float64)` | caliber=无官方文档, desc按列名推断; source=tushare ggt_top10; desc=港股通(深圳)卖出金额; needs_review=1 |
