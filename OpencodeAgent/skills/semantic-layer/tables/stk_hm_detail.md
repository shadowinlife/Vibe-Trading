# stk_hm_detail

游资每日交易明细，与 stk_hm_list 名录互补

| 项 | 值 |
|---|---|
| 领域 | `board` |
| 资产类别 | `stock` |
| 粒度 | 交易日-标的-游资 |
| 主键 | `trade_date`, `ts_code`, `hm_name` |
| 日期列 | `trade_date`（Date） |
| 数据水位 | 2026-12-16（落后 0 自然日） |
| 新鲜度 SLA | 1 天 |
| 权威行情表 | 否 |
| 可估值 | 否 |
| 状态 | ok |
| 行数 | 2,875 |
| 列数 | 8 |

## 单位

| 列 | 单位 |
|---|---|
| `buy_amount` | 元 |
| `sell_amount` | 元 |
| `net_amount` | 元 |

## 注意事项

- pk 含 hm_name；金额元

## 相关表

[`stk_hm_list`](stk_hm_list.md)

## 列清单（8 列，有注释 8 列）

| # | 列 | 类型 | 注释 |
|---:|---|---|---|
| 1 | `trade_date` | `Date` | source=tushare hm_detail; desc=交易日期 |
| 2 | `ts_code` | `String` | source=tushare hm_detail; desc=股票代码 |
| 3 | `ts_name` | `String` | source=tushare hm_detail; desc=股票名称 |
| 4 | `buy_amount` | `Float64` | unit=yuan (CNY); source=tushare hm_detail; desc=买入金额（元） |
| 5 | `sell_amount` | `Float64` | unit=yuan (CNY); source=tushare hm_detail; desc=卖出金额（元） |
| 6 | `net_amount` | `Float64` | unit=yuan (CNY); source=tushare hm_detail; desc=净买卖（元） |
| 7 | `hm_name` | `String` | source=tushare hm_detail; desc=游资名称 |
| 8 | `hm_orgs` | `String` | source=tushare hm_detail; desc=关联机构（一般为营业部或机构专用） |
