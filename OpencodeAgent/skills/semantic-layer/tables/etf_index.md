# etf_index

ETF 跟踪指数全量快照（上游官方口径），与 dim_etf_index_map 互补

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
| 行数 | 622 |
| 列数 | 8 |

## 相关表

[`dim_etf_index_map`](dim_etf_index_map.md), [`etf_basic`](etf_basic.md)

## 列清单（8 列，有注释 8 列）

| # | 列 | 类型 | 注释 |
|---:|---|---|---|
| 1 | `ts_code` | `String` | source=tushare etf_index; desc=指数代码 |
| 2 | `indx_name` | `String` | source=tushare etf_index; desc=指数全称 |
| 3 | `indx_csname` | `String` | source=tushare etf_index; desc=指数简称 |
| 4 | `pub_party_name` | `String` | source=tushare etf_index; desc=指数发布机构 |
| 5 | `pub_date` | `String` | source=tushare etf_index; desc=指数发布日期 |
| 6 | `base_date` | `String` | source=tushare etf_index; desc=指数基日 |
| 7 | `bp` | `Nullable(Float64)` | source=tushare etf_index; desc=指数基点(点) |
| 8 | `adj_circle` | `String` | source=tushare etf_index; desc=指数成份证券调整周期 |
