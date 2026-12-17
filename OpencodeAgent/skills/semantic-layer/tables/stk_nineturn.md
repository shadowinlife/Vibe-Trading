# stk_nineturn

神奇九转指标（nine_up_turn=+9 上九转 / nine_down_turn=-9 下九转）

| 项 | 值 |
|---|---|
| 领域 | `market` |
| 资产类别 | `stock` |
| 粒度 | 标的-交易日-频率 |
| 主键 | `ts_code`, `trade_date`, `freq` |
| 日期列 | `trade_date`（Date） |
| 数据水位 | 2026-12-16（落后 0 自然日） |
| 新鲜度 SLA | 1 天 |
| 权威行情表 | 否 |
| 可估值 | 否 |
| 状态 | ok |
| 行数 | 14,120,905 |
| 列数 | 13 |

## 注意事项

- trade_date 为 Date 类型 + 月分区（I15 修正，旧 String 误建已废弃）
- pk 含 freq（默认 daily），查询须带 freq 过滤或明确频率
- 价格/量/额列注释 needs_review，单位未登记

## 相关表

[`stk_factor_pro`](stk_factor_pro.md)

## 列清单（13 列，有注释 13 列）

| # | 列 | 类型 | 注释 |
|---:|---|---|---|
| 1 | `ts_code` | `String` | source=tushare stk_nineturn; desc=股票代码 |
| 2 | `trade_date` | `Date` | source=tushare stk_nineturn; desc=交易日期 |
| 3 | `freq` | `String` | source=tushare stk_nineturn; desc=频率(日daily) |
| 4 | `open` | `Float64` | source=tushare stk_nineturn; desc=开盘价; needs_review=1 |
| 5 | `high` | `Float64` | source=tushare stk_nineturn; desc=最高价; needs_review=1 |
| 6 | `low` | `Float64` | source=tushare stk_nineturn; desc=最低价; needs_review=1 |
| 7 | `close` | `Float64` | source=tushare stk_nineturn; desc=收盘价; needs_review=1 |
| 8 | `vol` | `Float64` | source=tushare stk_nineturn; desc=成交量; needs_review=1 |
| 9 | `amount` | `Float64` | source=tushare stk_nineturn; desc=成交额; needs_review=1 |
| 10 | `up_count` | `Float64` | source=tushare stk_nineturn; desc=上九转计数 |
| 11 | `down_count` | `Float64` | source=tushare stk_nineturn; desc=下九转计数 |
| 12 | `nine_up_turn` | `String` | source=tushare stk_nineturn; desc=是否上九转)+9表示上九转 |
| 13 | `nine_down_turn` | `String` | source=tushare stk_nineturn; desc=是否下九转-9表示下九转 |
