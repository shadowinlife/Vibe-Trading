# idx_ths_member

同花顺板块成分（ts_code 驱动，universe=idx_ths_classify，周日影子刷新）

| 项 | 值 |
|---|---|
| 领域 | `sector` |
| 资产类别 | `board` |
| 粒度 | 板块-成分股快照 |
| 主键 | `ts_code`, `con_code` |
| 日期列 | —（快照/无日期列） |
| 数据水位 | — |
| 新鲜度 SLA | 8 天 |
| 权威行情表 | 否 |
| 可估值 | 否 |
| 状态 | 快照 |
| 行数 | 352,960 |
| 列数 | 3 |

## 相关表

[`idx_ths_classify`](idx_ths_classify.md), [`idx_ths_daily`](idx_ths_daily.md)

## 列清单（3 列，有注释 3 列）

| # | 列 | 类型 | 注释 |
|---:|---|---|---|
| 1 | `ts_code` | `String` | source=tushare ths_member; desc=指数代码 |
| 2 | `con_code` | `String` | source=tushare ths_member; desc=股票代码 |
| 3 | `con_name` | `String` | source=tushare ths_member; desc=股票名称 |
