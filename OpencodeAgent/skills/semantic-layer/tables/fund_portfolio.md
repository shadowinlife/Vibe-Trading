# fund_portfolio

基金持仓（报告期维度，单页 8000 需分页）

| 项 | 值 |
|---|---|
| 领域 | `fund` |
| 资产类别 | `fund` |
| 粒度 | 标的-报告期-持仓标的 |
| 主键 | `ts_code`, `end_date`, `symbol` |
| 日期列 | `end_date`（Date） |
| 数据水位 | 2026-09-30（落后 77 自然日） |
| 新鲜度 SLA | 120 天 |
| 权威行情表 | 否 |
| 可估值 | 否 |
| 状态 | ok |
| 行数 | 14,417,894 |
| 列数 | 8 |

## 单位

| 列 | 单位 |
|---|---|
| `mkv` | 元 |
| `amount` | 股 |

## 注意事项

- stk_mkv_ratio/stk_float_ratio 列注释 needs_review；mkv 市值元、amount 持股数股

## 相关表

[`fund_info`](fund_info.md), [`fund_nav`](fund_nav.md)

## 列清单（8 列，有注释 8 列）

| # | 列 | 类型 | 注释 |
|---:|---|---|---|
| 1 | `ts_code` | `String` | source=tushare fund_portfolio; desc=TS基金代码 |
| 2 | `ann_date` | `String` | source=tushare fund_portfolio; desc=公告日期 |
| 3 | `end_date` | `Date` | source=tushare fund_portfolio; desc=截止日期 |
| 4 | `symbol` | `String` | source=tushare fund_portfolio; desc=股票代码 |
| 5 | `mkv` | `Float64` | unit=yuan (CNY); source=tushare fund_portfolio; desc=持有股票市值(元) |
| 6 | `amount` | `Float64` | unit=shares; source=tushare fund_portfolio; desc=持有股票数量（股） |
| 7 | `stk_mkv_ratio` | `Nullable(Float64)` | source=tushare fund_portfolio; desc=占股票市值比; needs_review=1 |
| 8 | `stk_float_ratio` | `Nullable(Float64)` | source=tushare fund_portfolio; desc=占流通股本比例; needs_review=1 |
