# fund_company

基金管理人全量快照（接口无 ts_code 列，name 唯一）

| 项 | 值 |
|---|---|
| 领域 | `fund` |
| 资产类别 | `fund` |
| 粒度 | 全量快照 |
| 主键 | `name` |
| 日期列 | —（快照/无日期列） |
| 数据水位 | — |
| 新鲜度 SLA | 30 天 |
| 权威行情表 | 否 |
| 可估值 | 否 |
| 状态 | 快照 |
| 行数 | 215 |
| 列数 | 17 |

## 注意事项

- pk 为 name；reg_capital 列注释 needs_review

## 相关表

[`fund_info`](fund_info.md), [`fund_manager`](fund_manager.md)

## 列清单（17 列，有注释 17 列）

| # | 列 | 类型 | 注释 |
|---:|---|---|---|
| 1 | `name` | `String` | source=tushare fund_company; desc=基金公司名称 |
| 2 | `shortname` | `String` | source=tushare fund_company; desc=简称 |
| 3 | `province` | `String` | source=tushare fund_company; desc=省份 |
| 4 | `city` | `String` | source=tushare fund_company; desc=城市 |
| 5 | `address` | `String` | source=tushare fund_company; desc=注册地址 |
| 6 | `phone` | `String` | source=tushare fund_company; desc=电话 |
| 7 | `office` | `String` | source=tushare fund_company; desc=办公地址 |
| 8 | `website` | `String` | source=tushare fund_company; desc=公司网址 |
| 9 | `chairman` | `String` | source=tushare fund_company; desc=法人代表 |
| 10 | `manager` | `String` | source=tushare fund_company; desc=总经理 |
| 11 | `reg_capital` | `Nullable(Float64)` | source=tushare fund_company; desc=注册资本; needs_review=1 |
| 12 | `setup_date` | `String` | source=tushare fund_company; desc=成立日期 |
| 13 | `end_date` | `String` | source=tushare fund_company; desc=公司终止日期 |
| 14 | `employees` | `Nullable(Float64)` | source=tushare fund_company; desc=员工总数 |
| 15 | `main_business` | `String` | source=tushare fund_company; desc=主要产品及业务 |
| 16 | `org_code` | `String` | source=tushare fund_company; desc=组织机构代码 |
| 17 | `credit_code` | `String` | source=tushare fund_company; desc=统一社会信用代码 |
