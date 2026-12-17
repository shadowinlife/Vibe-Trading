# fund_div

基金分红

| 项 | 值 |
|---|---|
| 领域 | `fund` |
| 资产类别 | `fund` |
| 粒度 | 标的-公告-分红进程 |
| 主键 | `ts_code`, `ann_date`, `div_proc` |
| 日期列 | `ann_date`（Date） |
| 数据水位 | 2026-12-16（落后 0 自然日） |
| 新鲜度 SLA | 14 天 |
| 权威行情表 | 否 |
| 可估值 | 否 |
| 状态 | ok |
| 行数 | 6,796 |
| 列数 | 16 |

## 单位

| 列 | 单位 |
|---|---|
| `div_cash` | 元 |
| `ear_distr` | 元 |
| `ear_amount` | 元 |
| `base_unit` | 万份 |

## 注意事项

- pk 含 div_proc；按 ann_date 增量

## 相关表

[`fund_nav`](fund_nav.md), [`fund_info`](fund_info.md)

## 列清单（16 列，有注释 16 列）

| # | 列 | 类型 | 注释 |
|---:|---|---|---|
| 1 | `ts_code` | `String` | source=tushare fund_div; desc=TS代码 |
| 2 | `ann_date` | `Date` | source=tushare fund_div; desc=公告日期 |
| 3 | `imp_anndate` | `String` | source=tushare fund_div; desc=分红实施公告日 |
| 4 | `base_date` | `String` | source=tushare fund_div; desc=分配收益基准日 |
| 5 | `div_proc` | `String` | source=tushare fund_div; desc=方案进度 |
| 6 | `record_date` | `String` | source=tushare fund_div; desc=权益登记日 |
| 7 | `ex_date` | `String` | source=tushare fund_div; desc=除息日 |
| 8 | `pay_date` | `String` | source=tushare fund_div; desc=派息日 |
| 9 | `earpay_date` | `String` | source=tushare fund_div; desc=收益支付日 |
| 10 | `net_ex_date` | `String` | source=tushare fund_div; desc=净值除权日 |
| 11 | `div_cash` | `Float64` | unit=yuan (CNY); source=tushare fund_div; desc=每份基金份额派息(元) |
| 12 | `base_unit` | `Nullable(Float64)` | unit=万份; source=tushare fund_div; desc=基准基金份额(万份) |
| 13 | `ear_distr` | `Float64` | unit=yuan (CNY); source=tushare fund_div; desc=可分配收益(元) |
| 14 | `ear_amount` | `Nullable(Float64)` | unit=yuan (CNY); source=tushare fund_div; desc=收益分配金额(元) |
| 15 | `account_date` | `String` | source=tushare fund_div; desc=红利再投资到账日 |
| 16 | `base_year` | `String` | source=tushare fund_div; desc=份额基准年度 |
