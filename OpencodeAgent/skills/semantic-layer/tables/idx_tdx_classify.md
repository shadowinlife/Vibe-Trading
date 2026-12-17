# idx_tdx_classify

通达信板块分类日快照（含板块股本/市值），20260601 起有数据

| 项 | 值 |
|---|---|
| 领域 | `sector` |
| 资产类别 | `board` |
| 粒度 | 板块-交易日 |
| 主键 | `ts_code`, `trade_date` |
| 日期列 | `trade_date`（Date） |
| 数据水位 | 2026-12-16（落后 0 自然日） |
| 新鲜度 SLA | 1 天 |
| 权威行情表 | 否 |
| 可估值 | 否 |
| 状态 | ok |
| 行数 | 82,797 |
| 列数 | 9 |

## 单位

| 列 | 单位 |
|---|---|
| `total_share` | 亿股 |
| `float_share` | 亿股 |
| `total_mv` | 亿元 |
| `float_mv` | 亿元 |
| `idx_count` | 只 |

## 相关表

[`idx_tdx_daily`](idx_tdx_daily.md), [`idx_tdx_member`](idx_tdx_member.md)

## 列清单（9 列，有注释 9 列）

| # | 列 | 类型 | 注释 |
|---:|---|---|---|
| 1 | `ts_code` | `String` | source=tushare tdx_index; desc=板块代码 |
| 2 | `trade_date` | `Date` | source=tushare tdx_index; desc=交易日期 |
| 3 | `name` | `String` | source=tushare tdx_index; desc=板块名称 |
| 4 | `idx_type` | `String` | source=tushare tdx_index; desc=板块类型 |
| 5 | `idx_count` | `Int64` | unit=stocks; source=tushare tdx_index; desc=成分个数 |
| 6 | `total_share` | `Nullable(Float64)` | unit=亿股; source=tushare tdx_index; desc=总股本(亿) |
| 7 | `float_share` | `Nullable(Float64)` | unit=亿股; source=tushare tdx_index; desc=流通股(亿) |
| 8 | `total_mv` | `Nullable(Float64)` | unit=亿元; source=tushare tdx_index; desc=总市值(亿) |
| 9 | `float_mv` | `Nullable(Float64)` | unit=亿元; source=tushare tdx_index; desc=流通市值(亿) |
