# fund_benchmark

基金业绩基准全量快照（mkt_idx_bmk）

| 项 | 值 |
|---|---|
| 领域 | `fund` |
| 资产类别 | `fund` |
| 粒度 | 全量快照 |
| 主键 | `ts_code` |
| 日期列 | —（快照/无日期列） |
| 数据水位 | — |
| 新鲜度 SLA | 30 天 |
| 权威行情表 | 否 |
| 可估值 | 否 |
| 状态 | 快照 |
| 行数 | 141 |
| 列数 | 8 |

## 相关表

[`dim_etf_index_map`](dim_etf_index_map.md), [`fund_info`](fund_info.md)

## 列清单（8 列，有注释 8 列）

| # | 列 | 类型 | 注释 |
|---:|---|---|---|
| 1 | `ts_code` | `String` | source=tushare mkt_idx_bmk; desc=TS代码 |
| 2 | `symbol` | `String` | source=tushare mkt_idx_bmk; desc=代码 |
| 3 | `name` | `String` | source=tushare mkt_idx_bmk; desc=指数简称 |
| 4 | `fullname` | `String` | source=tushare mkt_idx_bmk; desc=指数名称 |
| 5 | `bmk_level` | `String` | source=tushare mkt_idx_bmk; desc=基准库分层 一类库、二类库 |
| 6 | `bmk_type` | `String` | source=tushare mkt_idx_bmk; desc=基准类型 策略、宽基、行业主题 |
| 7 | `bmk_src` | `String` | source=tushare mkt_idx_bmk; desc=指数编制机构 |
| 8 | `idx_type` | `String` | source=tushare mkt_idx_bmk; desc=指数类型 策略类指数,规模类指数,主题类指数,综合类指数,行业类指数,风格类指数 |
