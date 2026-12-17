# stk_moneyflow_dc

个股资金流向（东财口径，超大/大/中/小单）

| 项 | 值 |
|---|---|
| 领域 | `moneyflow` |
| 资产类别 | `stock` |
| 粒度 | 标的-交易日 |
| 主键 | `trade_date`, `ts_code` |
| 日期列 | `trade_date`（Date） |
| 数据水位 | 2026-12-16（落后 0 自然日） |
| 新鲜度 SLA | 1 天 |
| 权威行情表 | 否 |
| 可估值 | 否 |
| 状态 | ok |
| 行数 | 4,199,282 |
| 列数 | 15 |

## 单位

| 列 | 单位 |
|---|---|
| `net_amount` | 万元 |
| `buy_elg_amount` | 万元 |
| `buy_lg_amount` | 万元 |

## 注意事项

- 金额万元（×10000→元）；*_rate 为百分比；close 列注释 needs_review
- 历史自 2024-01-01 起

## 相关表

[`stk_moneyflow`](stk_moneyflow.md), [`stk_moneyflow_ths`](stk_moneyflow_ths.md)

## 列清单（15 列，有注释 15 列）

| # | 列 | 类型 | 注释 |
|---:|---|---|---|
| 1 | `trade_date` | `Date` | source=tushare moneyflow_dc; desc=交易日期 |
| 2 | `ts_code` | `String` | source=tushare moneyflow_dc; desc=股票代码 |
| 3 | `name` | `String` | source=tushare moneyflow_dc; desc=股票名称 |
| 4 | `pct_chg` | `Float64` | unit=percent (%); source=tushare moneyflow_dc; desc=涨跌幅 |
| 5 | `close` | `Float64` | source=tushare moneyflow_dc; desc=最新价; needs_review=1 |
| 6 | `net_amount` | `Float64` | unit=万元 (ten-thousand CNY); source=tushare moneyflow_dc; desc=今日主力净流入额（万元） |
| 7 | `net_amount_rate` | `Float64` | unit=percent (%); source=tushare moneyflow_dc; desc=今日主力净流入净占比（%） |
| 8 | `buy_elg_amount` | `Float64` | unit=万元 (ten-thousand CNY); source=tushare moneyflow_dc; desc=今日超大单净流入额（万元） |
| 9 | `buy_elg_amount_rate` | `Float64` | unit=percent (%); source=tushare moneyflow_dc; desc=今日超大单净流入占比（%） |
| 10 | `buy_lg_amount` | `Float64` | unit=万元 (ten-thousand CNY); source=tushare moneyflow_dc; desc=今日大单净流入额（万元） |
| 11 | `buy_lg_amount_rate` | `Float64` | unit=percent (%); source=tushare moneyflow_dc; desc=今日大单净流入占比（%） |
| 12 | `buy_md_amount` | `Float64` | unit=万元 (ten-thousand CNY); source=tushare moneyflow_dc; desc=今日中单净流入额（万元） |
| 13 | `buy_md_amount_rate` | `Float64` | unit=percent (%); source=tushare moneyflow_dc; desc=今日中单净流入占比（%） |
| 14 | `buy_sm_amount` | `Float64` | unit=万元 (ten-thousand CNY); source=tushare moneyflow_dc; desc=今日小单净流入额（万元） |
| 15 | `buy_sm_amount_rate` | `Float64` | unit=percent (%); source=tushare moneyflow_dc; desc=今日小单净流入占比（%） |
