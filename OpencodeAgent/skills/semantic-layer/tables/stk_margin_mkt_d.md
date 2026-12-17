# stk_margin_mkt_d

两融市场每日统计（全市场余额/参与投资者数）

| 项 | 值 |
|---|---|
| 领域 | `margin` |
| 资产类别 | `market` |
| 粒度 | 交易日 |
| 主键 | `trade_date` |
| 日期列 | `trade_date`（Date） |
| 数据水位 | 2026-12-15（落后 1 自然日） |
| 新鲜度 SLA | 1 天 |
| 权威行情表 | 否 |
| 可估值 | 否 |
| 状态 | ok |
| 行数 | 1,685 |
| 列数 | 19 |

## 单位

| 列 | 单位 |
|---|---|
| `fin_balance` | 亿元 |
| `sec_balance` | 亿元 |
| `total_balance` | 亿元 |
| `fin_buy_amt` | 亿元 |

## 注意事项

- 全市场余额亿元，与个股 stk_margin（元）不同，见 R9；balance_ratio 百分比

## 相关表

[`stk_margin_sum`](stk_margin_sum.md), [`stk_margin_mkt_m`](stk_margin_mkt_m.md)

## 列清单（19 列，有注释 19 列）

| # | 列 | 类型 | 注释 |
|---:|---|---|---|
| 1 | `trade_date` | `Date` | source=tushare margin_mkt_d; desc=交易日期 |
| 2 | `fin_balance` | `Float64` | unit=亿元; source=tushare margin_mkt_d; desc=融资余额（亿） |
| 3 | `sec_balance` | `Float64` | unit=亿元; source=tushare margin_mkt_d; desc=融券余额（亿） |
| 4 | `total_balance` | `Float64` | unit=亿元; source=tushare margin_mkt_d; desc=融资融券余额（亿） |
| 5 | `balance_ratio` | `Float64` | unit=percent (%); source=tushare margin_mkt_d; desc=两融余额占A股流通市值比重(%) |
| 6 | `fin_buy_amt` | `Float64` | unit=亿元; source=tushare margin_mkt_d; desc=融资买入额（亿） |
| 7 | `sec_sell_amt` | `Float64` | unit=亿元; source=tushare margin_mkt_d; desc=融券卖出额（亿） |
| 8 | `total_trade_amt` | `Float64` | unit=亿元; source=tushare margin_mkt_d; desc=融资融券交易额（亿） |
| 9 | `trade_amt_ratio` | `Float64` | unit=ratio; caliber=原值小数(非百分值); source=tushare margin_mkt_d; desc=两融交易额占A股交易额比重（原值，小数） |
| 10 | `broker_num` | `Int64` | source=tushare margin_mkt_d; desc=证券公司数量（家） |
| 11 | `branch_num` | `Int64` | source=tushare margin_mkt_d; desc=营业部数量（家） |
| 12 | `individual_investor_num` | `Float64` | source=tushare margin_mkt_d; desc=个人投资者数量（万名） |
| 13 | `institution_investor_num` | `Int64` | source=tushare margin_mkt_d; desc=机构投资者数量（家） |
| 14 | `trading_investor_num` | `Int64` | source=tushare margin_mkt_d; desc=参与交易的投资者数量（名） |
| 15 | `debt_investor_num` | `Int64` | source=tushare margin_mkt_d; desc=有融资融券负债的投资者数量（名） |
| 16 | `collateral_sec_mcap` | `Float64` | unit=亿元; source=tushare margin_mkt_d; desc=可充抵保证金证券市值（亿元） |
| 17 | `collateral_cash` | `Float64` | unit=亿元; source=tushare margin_mkt_d; desc=担保资金（亿元） |
| 18 | `collateral_total` | `Float64` | unit=亿元; source=tushare margin_mkt_d; desc=担保物总价值（亿元） |
| 19 | `maintenance_ratio` | `Float64` | unit=ratio; caliber=原值小数(非百分值); source=tushare margin_mkt_d; desc=平均维持担保比例（原值，小数） |
