# stk_kpl_concept

开盘啦题材成分，与 stk_kpl_list 榜单互补

| 项 | 值 |
|---|---|
| 领域 | `board` |
| 资产类别 | `board` |
| 粒度 | 交易日-题材 |
| 主键 | `trade_date`, `ts_code` |
| 日期列 | `trade_date`（Date） |
| 数据水位 | 2026-12-16（落后 0 自然日） |
| 新鲜度 SLA | 1 天 |
| 权威行情表 | 否 |
| 可估值 | 否 |
| 状态 | ok |
| 行数 | 99,739 |
| 列数 | 5 |

## 注意事项

- z_t_num/up_num 列注释 needs_review

## 相关表

[`stk_kpl_list`](stk_kpl_list.md)

## 列清单（5 列，有注释 5 列）

| # | 列 | 类型 | 注释 |
|---:|---|---|---|
| 1 | `trade_date` | `Date` | source=tushare kpl_concept; desc=交易日期 |
| 2 | `ts_code` | `String` | source=tushare kpl_concept; desc=题材ID |
| 3 | `name` | `String` | source=tushare kpl_concept; desc=题材名称 |
| 4 | `z_t_num` | `String` | source=tushare kpl_concept; desc=z_t_num(文档描述缺失); needs_review=1 |
| 5 | `up_num` | `String` | source=tushare kpl_concept; desc=up_num(文档描述缺失); needs_review=1 |
