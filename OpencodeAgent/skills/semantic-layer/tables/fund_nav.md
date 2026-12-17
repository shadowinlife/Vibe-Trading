# fund_nav

公募基金净值（nav_date 维度，含单位/累计/复权净值）

| 项 | 值 |
|---|---|
| 领域 | `fund` |
| 资产类别 | `fund` |
| 粒度 | 标的-净值日 |
| 主键 | `ts_code`, `nav_date` |
| 日期列 | `nav_date`（Date） |
| 数据水位 | 2026-12-16（落后 0 自然日） |
| 新鲜度 SLA | 1 天 |
| 权威行情表 | 否 |
| 可估值 | 否 |
| 状态 | ok |
| 行数 | 29,648,467 |
| 列数 | 9 |

## 单位

| 列 | 单位 |
|---|---|
| `unit_nav` | 元 |
| `accum_nav` | 元 |
| `adj_nav` | 元 |
| `net_asset` | 元 |

## 注意事项

- 日期列是 nav_date（不是 trade_date）；accum_div/update_flag 列注释 needs_review

## 相关表

[`fund_daily`](fund_daily.md), [`fund_info`](fund_info.md)

## 列清单（9 列，有注释 9 列）

| # | 列 | 类型 | 注释 |
|---:|---|---|---|
| 1 | `ts_code` | `String` | source=tushare fund_nav; desc=TS代码 |
| 2 | `ann_date` | `String` | source=tushare fund_nav; desc=公告日期 |
| 3 | `nav_date` | `Date` | source=tushare fund_nav; desc=净值日期 |
| 4 | `unit_nav` | `Float64` | unit=yuan (CNY); source=tushare fund_nav; desc=单位净值 |
| 5 | `accum_nav` | `Float64` | unit=yuan (CNY); source=tushare fund_nav; desc=累计净值 |
| 6 | `accum_div` | `Nullable(Float64)` | source=tushare fund_nav; desc=累计分红; needs_review=1 |
| 7 | `net_asset` | `String` | unit=yuan (CNY); source=tushare fund_nav; desc=资产净值 |
| 8 | `adj_nav` | `Nullable(Float64)` | unit=yuan (CNY); source=tushare fund_nav; desc=复权单位净值 |
| 9 | `update_flag` | `String` | source=tushare fund_nav; desc=update_flag(文档描述缺失); needs_review=1 |
