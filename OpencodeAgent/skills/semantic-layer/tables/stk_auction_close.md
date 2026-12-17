# stk_auction_close

收盘集合竞价（15:00 竞价 OHLC + vwap）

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
| 行数 | 15,409,207 |
| 列数 | 9 |

## 单位

| 列 | 单位 |
|---|---|
| `vol` | 股 |
| `amount` | 元 |

## 注意事项

- vol 单位是股、amount 是元，与日线（vol 手/amount 千元）不同，不要照抄
- OHLC/vwap 列注释 needs_review

## 相关表

[`stk_auction_open`](stk_auction_open.md), [`stk_daily`](stk_daily.md)

## 列清单（9 列，有注释 9 列）

| # | 列 | 类型 | 注释 |
|---:|---|---|---|
| 1 | `ts_code` | `String` | source=tushare stk_auction_c; desc=股票代码 |
| 2 | `trade_date` | `Date` | source=tushare stk_auction_c; desc=交易日期 |
| 3 | `close` | `Float64` | source=tushare stk_auction_c; desc=收盘集合竞价收盘价; needs_review=1 |
| 4 | `open` | `Float64` | source=tushare stk_auction_c; desc=收盘集合竞价开盘价; needs_review=1 |
| 5 | `high` | `Float64` | source=tushare stk_auction_c; desc=收盘集合竞价最高价; needs_review=1 |
| 6 | `low` | `Float64` | source=tushare stk_auction_c; desc=收盘集合竞价最低价; needs_review=1 |
| 7 | `vol` | `Float64` | unit=shares; source=tushare stk_auction_c; desc=收盘集合竞价成交量（股） |
| 8 | `amount` | `Float64` | unit=yuan (CNY); source=tushare stk_auction_c; desc=收盘集合竞价成交额（元 ） |
| 9 | `vwap` | `Float64` | source=tushare stk_auction_c; desc=收盘集合竞价均价; needs_review=1 |
