# stk_moneyflow_cnt_ths

概念板块资金流向（同花顺口径，ts_code 为概念板块代码）

| 项 | 值 |
|---|---|
| 领域 | `moneyflow` |
| 资产类别 | `board` |
| 粒度 | 概念板块-交易日 |
| 主键 | `trade_date`, `ts_code` |
| 日期列 | `trade_date`（Date） |
| 数据水位 | 2026-12-16（落后 0 自然日） |
| 新鲜度 SLA | 1 天 |
| 权威行情表 | 否 |
| 可估值 | 否 |
| 状态 | ok |
| 行数 | 183,648 |
| 列数 | 12 |

## 单位

| 列 | 单位 |
|---|---|
| `net_amount` | 亿元 |
| `net_buy_amount` | 亿元 |
| `net_sell_amount` | 亿元 |

## 注意事项

- 金额亿元（×1e8→元），与个股资金流（万元）不同，严禁跨表照抄，见 R9
- close_price 列注释 needs_review

## 相关表

[`stk_moneyflow_ind_ths`](stk_moneyflow_ind_ths.md), [`stk_moneyflow_ind_dc`](stk_moneyflow_ind_dc.md)

## 列清单（12 列，有注释 12 列）

| # | 列 | 类型 | 注释 |
|---:|---|---|---|
| 1 | `trade_date` | `Date` | source=tushare moneyflow_cnt_ths; desc=交易日期 |
| 2 | `ts_code` | `String` | source=tushare moneyflow_cnt_ths; desc=板块代码 |
| 3 | `name` | `String` | source=tushare moneyflow_cnt_ths; desc=板块名称 |
| 4 | `lead_stock` | `String` | source=tushare moneyflow_cnt_ths; desc=领涨股票名称 |
| 5 | `close_price` | `Float64` | source=tushare moneyflow_cnt_ths; desc=最新价; needs_review=1 |
| 6 | `pct_chg` | `Float64` | unit=percent (%); source=tushare moneyflow_cnt_ths; desc=行业涨跌幅 |
| 7 | `industry_index` | `Float64` | unit=dimensionless; source=tushare moneyflow_cnt_ths; desc=板块指数点位 |
| 8 | `company_num` | `Int64` | unit=stocks; source=tushare moneyflow_cnt_ths; desc=公司数量 |
| 9 | `pct_change_stock` | `Float64` | unit=percent (%); source=tushare moneyflow_cnt_ths; desc=领涨股涨跌幅 |
| 10 | `net_buy_amount` | `Float64` | unit=亿元; source=tushare moneyflow_cnt_ths; desc=流入资金(亿元) |
| 11 | `net_sell_amount` | `Float64` | unit=亿元; source=tushare moneyflow_cnt_ths; desc=流出资金(亿元) |
| 12 | `net_amount` | `Float64` | unit=亿元; source=tushare moneyflow_cnt_ths; desc=净额(亿元) |
