# stk_broker_recommend

券商月度金股

| 项 | 值 |
|---|---|
| 领域 | `board` |
| 资产类别 | `stock` |
| 粒度 | 月-券商-标的 |
| 主键 | `month`, `broker`, `ts_code` |
| 日期列 | —（快照/无日期列） |
| 数据水位 | — |
| 新鲜度 SLA | 50 天 |
| 权威行情表 | 否 |
| 可估值 | 否 |
| 状态 | 快照 |
| 行数 | 16,750 |
| 列数 | 4 |

## 注意事项

- month 为 YYYYMM 字符串，无日期列；月度发布

## 相关表

[`stk_info`](stk_info.md)

## 列清单（4 列，有注释 4 列）

| # | 列 | 类型 | 注释 |
|---:|---|---|---|
| 1 | `month` | `String` | source=tushare broker_recommend; desc=月度 |
| 2 | `broker` | `String` | source=tushare broker_recommend; desc=券商 |
| 3 | `ts_code` | `String` | source=tushare broker_recommend; desc=股票代码 |
| 4 | `name` | `String` | source=tushare broker_recommend; desc=股票简称 |
