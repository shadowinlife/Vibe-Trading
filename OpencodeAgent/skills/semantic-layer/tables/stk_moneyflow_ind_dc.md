# stk_moneyflow_ind_dc

板块资金流向（东财口径，content_type 区分行业/概念/地域）

| 项 | 值 |
|---|---|
| 领域 | `moneyflow` |
| 资产类别 | `board` |
| 粒度 | 板块-交易日-类型 |
| 主键 | `trade_date`, `ts_code`, `content_type` |
| 日期列 | `trade_date`（Date） |
| 数据水位 | 2026-12-16（落后 0 自然日） |
| 新鲜度 SLA | 1 天 |
| 权威行情表 | 否 |
| 可估值 | 否 |
| 状态 | ok |
| 行数 | 411,200 |
| 列数 | 18 |

## 单位

| 列 | 单位 |
|---|---|
| `net_amount` | 元 |
| `buy_elg_amount` | 元 |
| `buy_lg_amount` | 元 |

## 注意事项

- 金额元（yuan CNY，factor 1），与个股资金流（万元）/同花顺板块（亿元）都不同，见 R9
- ts_code 为东财板块代码（BK*）；pk 含 content_type

## 相关表

[`stk_moneyflow_ind_ths`](stk_moneyflow_ind_ths.md), [`idx_daily_dc`](idx_daily_dc.md)

## 列清单（18 列，有注释 18 列）

| # | 列 | 类型 | 注释 |
|---:|---|---|---|
| 1 | `trade_date` | `Date` | source=tushare moneyflow_ind_dc; desc=交易日期 |
| 2 | `content_type` | `String` | source=tushare moneyflow_ind_dc; desc=数据类型 |
| 3 | `ts_code` | `String` | source=tushare moneyflow_ind_dc; desc=DC板块代码（行业、概念、地域） |
| 4 | `name` | `String` | source=tushare moneyflow_ind_dc; desc=板块名称 |
| 5 | `pct_chg` | `Float64` | unit=percent (%); source=tushare moneyflow_ind_dc; desc=板块涨跌幅（%） |
| 6 | `close` | `Float64` | unit=dimensionless; source=tushare moneyflow_ind_dc; desc=板块最新指数 |
| 7 | `net_amount` | `Float64` | unit=yuan (CNY); caliber=文档口径(元), 与stk_moneyflow_dc(万元)不同; source=tushare moneyflow_ind_dc; desc=今日主力净流入 净额（元） |
| 8 | `net_amount_rate` | `Float64` | unit=percent (%); source=tushare moneyflow_ind_dc; desc=今日主力净流入净占比% |
| 9 | `buy_elg_amount` | `Float64` | unit=yuan (CNY); caliber=文档口径(元), 与stk_moneyflow_dc(万元)不同; source=tushare moneyflow_ind_dc; desc=今日超大单净流入 净额（元） |
| 10 | `buy_elg_amount_rate` | `Float64` | unit=percent (%); source=tushare moneyflow_ind_dc; desc=今日超大单净流入 净占比% |
| 11 | `buy_lg_amount` | `Float64` | unit=yuan (CNY); caliber=文档口径(元), 与stk_moneyflow_dc(万元)不同; source=tushare moneyflow_ind_dc; desc=今日大单净流入 净额（元） |
| 12 | `buy_lg_amount_rate` | `Float64` | unit=percent (%); source=tushare moneyflow_ind_dc; desc=今日大单净流入 净占比% |
| 13 | `buy_md_amount` | `Float64` | unit=yuan (CNY); caliber=文档口径(元), 与stk_moneyflow_dc(万元)不同; source=tushare moneyflow_ind_dc; desc=今日中单净流入 净额（元） |
| 14 | `buy_md_amount_rate` | `Float64` | unit=percent (%); source=tushare moneyflow_ind_dc; desc=今日中单净流入 净占比% |
| 15 | `buy_sm_amount` | `Float64` | unit=yuan (CNY); caliber=文档口径(元), 与stk_moneyflow_dc(万元)不同; source=tushare moneyflow_ind_dc; desc=今日小单净流入 净额（元） |
| 16 | `buy_sm_amount_rate` | `Float64` | unit=percent (%); source=tushare moneyflow_ind_dc; desc=今日小单净流入 净占比% |
| 17 | `buy_sm_amount_stock` | `String` | source=tushare moneyflow_ind_dc; desc=今日主力净流入最大股 |
| 18 | `rank` | `Int64` | source=tushare moneyflow_ind_dc; desc=序号 |
