# fund_manager

基金经理全量快照（>5000 行需分页）

| 项 | 值 |
|---|---|
| 领域 | `fund` |
| 资产类别 | `fund` |
| 粒度 | 全量快照 |
| 主键 | `ts_code`, `name`, `begin_date` |
| 日期列 | —（快照/无日期列） |
| 数据水位 | — |
| 新鲜度 SLA | 30 天 |
| 权威行情表 | 否 |
| 可估值 | 否 |
| 状态 | 快照 |
| 行数 | 5,000 |
| 列数 | 10 |

## 相关表

[`fund_info`](fund_info.md), [`fund_company`](fund_company.md)

## 列清单（10 列，有注释 10 列）

| # | 列 | 类型 | 注释 |
|---:|---|---|---|
| 1 | `ts_code` | `String` | source=tushare fund_manager; desc=基金代码 |
| 2 | `ann_date` | `String` | source=tushare fund_manager; desc=公告日期 |
| 3 | `name` | `String` | source=tushare fund_manager; desc=基金经理姓名 |
| 4 | `gender` | `String` | source=tushare fund_manager; desc=性别 F:女 M:男 |
| 5 | `birth_year` | `String` | source=tushare fund_manager; desc=出生年份 |
| 6 | `edu` | `String` | source=tushare fund_manager; desc=学历 |
| 7 | `nationality` | `String` | source=tushare fund_manager; desc=国籍 |
| 8 | `begin_date` | `String` | source=tushare fund_manager; desc=任职日期 |
| 9 | `end_date` | `String` | source=tushare fund_manager; desc=离任日期 |
| 10 | `resume` | `String` | source=tushare fund_manager; desc=简历 |
