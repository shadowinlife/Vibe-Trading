# idx_ths_classify

同花顺板块分类快照（概念/行业/地域/风格，约 2517 条），ts_code 形如 885556.TI

| 项 | 值 |
|---|---|
| 领域 | `sector` |
| 资产类别 | `board` |
| 粒度 | 全量快照 |
| 主键 | `ts_code` |
| 日期列 | —（快照/无日期列） |
| 数据水位 | — |
| 新鲜度 SLA | 30 天 |
| 权威行情表 | 否 |
| 可估值 | 否 |
| 状态 | 快照 |
| 行数 | 2,517 |
| 列数 | 6 |

## 单位

| 列 | 单位 |
|---|---|
| `count` | 只 |

## 相关表

[`idx_ths_daily`](idx_ths_daily.md), [`idx_ths_member`](idx_ths_member.md)

## 列清单（6 列，有注释 6 列）

| # | 列 | 类型 | 注释 |
|---:|---|---|---|
| 1 | `ts_code` | `String` | source=tushare ths_index; desc=代码 |
| 2 | `name` | `String` | source=tushare ths_index; desc=名称 |
| 3 | `count` | `Nullable(Float64)` | unit=stocks; source=tushare ths_index; desc=成分个数 |
| 4 | `exchange` | `String` | source=tushare ths_index; desc=交易所 |
| 5 | `list_date` | `String` | source=tushare ths_index; desc=上市日期 |
| 6 | `type` | `String` | source=tushare ths_index; desc=N概念指数S特色指数 |
