# stk_margin_coll

两融担保券统计（逐券担保数量/市值/折算率）

| 项 | 值 |
|---|---|
| 领域 | `margin` |
| 资产类别 | `stock` |
| 粒度 | 交易日-标的-序号 |
| 主键 | `trade_date`, `ts_code`, `seq_no` |
| 日期列 | `trade_date`（Date） |
| 数据水位 | 2026-12-15（落后 1 自然日） |
| 新鲜度 SLA | 1 天 |
| 权威行情表 | 否 |
| 可估值 | 否 |
| 状态 | ok |
| 行数 | 8,293,334 |
| 列数 | 10 |

## 单位

| 列 | 单位 |
|---|---|
| `qty` | 万股 |
| `pre_qty` | 万股 |
| `change_qty` | 万股 |
| `guar_mcap` | 亿元 |
| `total_mcap` | 亿元 |
| `guar_ratio` | 百分比 |

## 注意事项

- pk 含 seq_no；担保数量万股、市值亿元

## 相关表

[`stk_margin`](stk_margin.md)

## 列清单（10 列，有注释 10 列）

| # | 列 | 类型 | 注释 |
|---:|---|---|---|
| 1 | `trade_date` | `Date` | source=tushare margin_coll; desc=统计日期，YYYYMMDD |
| 2 | `ts_code` | `String` | source=tushare margin_coll; desc=股票代码 |
| 3 | `seq_no` | `Int64` | source=tushare margin_coll; desc=序号 |
| 4 | `name` | `String` | source=tushare margin_coll; desc=股票名称 |
| 5 | `pre_qty` | `Float64` | unit=万股; source=tushare margin_coll; desc=上一交易日担保证券数量（万股） |
| 6 | `change_qty` | `Float64` | unit=万股; source=tushare margin_coll; desc=当日担保证券数量变动（万股） |
| 7 | `qty` | `Float64` | unit=万股; source=tushare margin_coll; desc=当日担保证券数量（万股） |
| 8 | `guar_mcap` | `Float64` | unit=亿元; source=tushare margin_coll; desc=担保证券市值（亿元） |
| 9 | `total_mcap` | `Float64` | unit=亿元; source=tushare margin_coll; desc=证券总市值（亿元） |
| 10 | `guar_ratio` | `Float64` | unit=percent (%); source=tushare margin_coll; desc=担保证券市值占该证券总市值比重（%） |
