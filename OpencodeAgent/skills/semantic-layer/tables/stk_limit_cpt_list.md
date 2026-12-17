# stk_limit_cpt_list

涨停最强板块统计（ts_code 为板块代码）

| 项 | 值 |
|---|---|
| 领域 | `board` |
| 资产类别 | `board` |
| 粒度 | 交易日-板块 |
| 主键 | `trade_date`, `ts_code` |
| 日期列 | `trade_date`（Date） |
| 数据水位 | 2026-12-16（落后 0 自然日） |
| 新鲜度 SLA | 1 天 |
| 权威行情表 | 否 |
| 可估值 | 否 |
| 状态 | ok |
| 行数 | 9,628 |
| 列数 | 9 |

## 单位

| 列 | 单位 |
|---|---|
| `pct_chg` | 百分比 |
| `days` | 天 |
| `cons_nums` | 只 |
| `up_nums` | 只 |

## 相关表

[`stk_limit_step`](stk_limit_step.md), [`stk_kpl_concept`](stk_kpl_concept.md)

## 列清单（9 列，有注释 9 列）

| # | 列 | 类型 | 注释 |
|---:|---|---|---|
| 1 | `ts_code` | `String` | source=tushare limit_cpt_list; desc=板块代码 |
| 2 | `name` | `String` | source=tushare limit_cpt_list; desc=板块名称 |
| 3 | `trade_date` | `Date` | source=tushare limit_cpt_list; desc=交易日期 |
| 4 | `days` | `Int64` | unit=days; source=tushare limit_cpt_list; desc=上榜天数 |
| 5 | `up_stat` | `String` | source=tushare limit_cpt_list; desc=连板高度 |
| 6 | `cons_nums` | `String` | unit=stocks; source=tushare limit_cpt_list; desc=连板家数 |
| 7 | `up_nums` | `Int64` | unit=stocks; source=tushare limit_cpt_list; desc=涨停家数 |
| 8 | `pct_chg` | `Float64` | unit=percent (%); source=tushare limit_cpt_list; desc=涨跌幅% |
| 9 | `rank` | `Int64` | source=tushare limit_cpt_list; desc=板块热点排名 |
