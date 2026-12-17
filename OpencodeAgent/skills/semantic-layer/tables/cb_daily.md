# cb_daily

可转债日线行情

| 项 | 值 |
|---|---|
| 领域 | `cb` |
| 资产类别 | `cb` |
| 粒度 | 标的-交易日 |
| 主键 | `ts_code`, `trade_date` |
| 日期列 | `trade_date`（Date） |
| 数据水位 | 2026-12-16（落后 0 自然日） |
| 新鲜度 SLA | 1 天 |
| 权威行情表 | 否 |
| 可估值 | 否 |
| 状态 | ok |
| 行数 | 708,378 |
| 列数 | 11 |

## 单位

| 列 | 单位 |
|---|---|
| `close` | 元 |
| `pct_chg` | 百分比 |
| `vol` | 手 |
| `amount` | 万元 |

## 注意事项

- amount 万元（与股票日线千元不同）；价格元

## 相关表

[`cb_basic`](cb_basic.md), [`cb_issue`](cb_issue.md)

## 列清单（11 列，有注释 11 列）

| # | 列 | 类型 | 注释 |
|---:|---|---|---|
| 1 | `ts_code` | `String` | source=tushare cb_daily; desc=转债代码 |
| 2 | `trade_date` | `Date` | source=tushare cb_daily; desc=交易日期 |
| 3 | `pre_close` | `Float64` | unit=yuan (CNY); source=tushare cb_daily; desc=昨收盘价(元) |
| 4 | `open` | `Float64` | unit=yuan (CNY); source=tushare cb_daily; desc=开盘价(元) |
| 5 | `high` | `Float64` | unit=yuan (CNY); source=tushare cb_daily; desc=最高价(元) |
| 6 | `low` | `Float64` | unit=yuan (CNY); source=tushare cb_daily; desc=最低价(元) |
| 7 | `close` | `Float64` | unit=yuan (CNY); source=tushare cb_daily; desc=收盘价(元) |
| 8 | `change` | `Float64` | unit=yuan (CNY); source=tushare cb_daily; desc=涨跌(元) |
| 9 | `pct_chg` | `Float64` | unit=percent (%); source=tushare cb_daily; desc=涨跌幅(%) |
| 10 | `vol` | `Float64` | unit=lots; source=tushare cb_daily; desc=成交量(手) |
| 11 | `amount` | `Float64` | unit=万元 (ten-thousand CNY); source=tushare cb_daily; desc=成交金额(万元) |
