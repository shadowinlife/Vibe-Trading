# idx_tdx_member

通达信板块成分日快照（单页 3000 需分页）

| 项 | 值 |
|---|---|
| 领域 | `sector` |
| 资产类别 | `board` |
| 粒度 | 板块-成分股-交易日 |
| 主键 | `trade_date`, `ts_code`, `con_code` |
| 日期列 | `trade_date`（Date） |
| 数据水位 | 2026-12-16（落后 0 自然日） |
| 新鲜度 SLA | 1 天 |
| 权威行情表 | 否 |
| 可估值 | 否 |
| 状态 | ok |
| 行数 | 13,571,051 |
| 列数 | 4 |

## 注意事项

- 1357 万行，按 trade_date + ts_code 过滤

## 相关表

[`idx_tdx_classify`](idx_tdx_classify.md), [`idx_tdx_daily`](idx_tdx_daily.md)

## 列清单（4 列，有注释 4 列）

| # | 列 | 类型 | 注释 |
|---:|---|---|---|
| 1 | `ts_code` | `String` | source=tushare tdx_member; desc=板块代码 |
| 2 | `trade_date` | `Date` | source=tushare tdx_member; desc=交易日期 |
| 3 | `con_code` | `String` | source=tushare tdx_member; desc=成分股票代码 |
| 4 | `con_name` | `String` | source=tushare tdx_member; desc=成分股票名称 |
