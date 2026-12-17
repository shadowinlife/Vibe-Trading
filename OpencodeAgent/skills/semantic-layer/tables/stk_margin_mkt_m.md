# stk_margin_mkt_m

两融市场月度统计，次月上旬发布

| 项 | 值 |
|---|---|
| 领域 | `margin` |
| 资产类别 | `market` |
| 粒度 | 月（YYYYMM） |
| 主键 | `month` |
| 日期列 | —（快照/无日期列） |
| 数据水位 | — |
| 新鲜度 SLA | 50 天 |
| 权威行情表 | 否 |
| 可估值 | 否 |
| 状态 | 快照 |
| 行数 | 143 |
| 列数 | 19 |

## 单位

| 列 | 单位 |
|---|---|
| `rzye` | 亿元 |
| `rzmre` | 亿元 |
| `rzrqye` | 亿元 |

## 注意事项

- month 为 YYYYMM 字符串，无日期列；余额亿元；次月上旬发布，平日无新数据属正常

## 相关表

[`stk_margin_mkt_d`](stk_margin_mkt_d.md)

## 列清单（19 列，有注释 19 列）

| # | 列 | 类型 | 注释 |
|---:|---|---|---|
| 1 | `month` | `String` | source=tushare margin_mkt_m; desc=统计月份：YYYYMM |
| 2 | `tgt_sec_cnt` | `String` | source=tushare margin_mkt_m; desc=标的证券数量（只） |
| 3 | `rzmre` | `Float64` | unit=亿元; source=tushare margin_mkt_m; desc=融资买入金额（亿元） |
| 4 | `rq_mre_amt` | `Float64` | unit=亿元; source=tushare margin_mkt_m; desc=融券卖出金额（亿元） |
| 5 | `rzrq_mre_amt` | `Float64` | unit=亿元; source=tushare margin_mkt_m; desc=融资融券交易金额（亿元） |
| 6 | `rzye` | `Float64` | unit=亿元; source=tushare margin_mkt_m; desc=融资余额（亿元） |
| 7 | `rqye` | `Float64` | unit=亿元; source=tushare margin_mkt_m; desc=融券余额（亿元） |
| 8 | `rzrqye` | `Float64` | unit=亿元; source=tushare margin_mkt_m; desc=融资融券余额合计（亿元） |
| 9 | `broker_cnt` | `String` | source=tushare margin_mkt_m; desc=证券公司家数（家） |
| 10 | `dept_cnt` | `String` | source=tushare margin_mkt_m; desc=营业部数量（家） |
| 11 | `end_acct_cnt` | `Float64` | source=tushare margin_mkt_m; desc=期末账户数（户） |
| 12 | `new_acct_cnt` | `Float64` | source=tushare margin_mkt_m; desc=本期新开户数（户） |
| 13 | `margin_stk_val` | `Float64` | unit=亿元; source=tushare margin_mkt_m; desc=可充抵保证金证券市值-股票（亿元） |
| 14 | `margin_bond_fund` | `Float64` | unit=亿元; source=tushare margin_mkt_m; desc=可充抵保证金证券市值-债券基金及其他（亿元） |
| 15 | `margin_sec_val` | `Float64` | unit=亿元; source=tushare margin_mkt_m; desc=可充抵保证金证券市值-小计（亿元） |
| 16 | `margin_cash` | `Float64` | unit=亿元; source=tushare margin_mkt_m; desc=担保资金（亿元） |
| 17 | `margin_other_val` | `Float64` | unit=亿元; source=tushare margin_mkt_m; desc=其他担保物价值（亿元） |
| 18 | `margin_total_val` | `Float64` | unit=亿元; source=tushare margin_mkt_m; desc=担保物合计（亿元） |
| 19 | `avg_maint_ratio` | `Float64` | unit=percent (%); source=tushare margin_mkt_m; desc=全市场平均维持担保比例（%） |
