# idx_sw_daily

申万行业日线（点位/成交额/pe/pb/市值）

| 项 | 值 |
|---|---|
| 领域 | `sector` |
| 资产类别 | `board` |
| 粒度 | 行业-交易日 |
| 主键 | `ts_code`, `trade_date` |
| 日期列 | `trade_date`（Date） |
| 数据水位 | 2026-12-16（落后 0 自然日） |
| 新鲜度 SLA | 1 天 |
| 权威行情表 | 否 |
| 可估值 | 是 |
| 状态 | ok |
| 行数 | 2,403,546 |
| 列数 | 15 |

## 注意事项

- 涨跌幅列名仍是 pct_change（本表未改名，与其余 idx_* 的 pct_chg 不同）
- 列注释未登记，单位按 Tushare sw_daily 口径，引用前核实

## 相关表

[`idx_sw_classify`](idx_sw_classify.md), [`idx_sw_member_all`](idx_sw_member_all.md)

## 列清单（15 列，有注释 0 列）

| # | 列 | 类型 | 注释 |
|---:|---|---|---|
| 1 | `ts_code` | `String` | — |
| 2 | `trade_date` | `Date` | — |
| 3 | `name` | `String` | — |
| 4 | `open` | `Float64` | — |
| 5 | `low` | `Float64` | — |
| 6 | `high` | `Float64` | — |
| 7 | `close` | `Float64` | — |
| 8 | `change` | `Float64` | — |
| 9 | `pct_change` | `Float64` | — |
| 10 | `vol` | `Float64` | — |
| 11 | `amount` | `Float64` | — |
| 12 | `pe` | `Nullable(Float64)` | — |
| 13 | `pb` | `Float64` | — |
| 14 | `float_mv` | `Float64` | — |
| 15 | `total_mv` | `Float64` | — |

> 本表列注释未登记。单位/口径以 `RULES.md` R7 为准，仍不确定时在结论中标注「单位未登记」。
