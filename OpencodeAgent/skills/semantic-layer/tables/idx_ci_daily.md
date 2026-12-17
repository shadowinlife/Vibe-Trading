# idx_ci_daily

中信行业指数日行情

| 项 | 值 |
|---|---|
| 领域 | `sector` |
| 资产类别 | `board` |
| 粒度 | 行业-交易日 |
| 主键 | `ts_code`, `trade_date` |
| 日期列 | `trade_date`（Date） |
| 数据水位 | 2026-12-16（落后 0 自然日） |
| 新鲜度 SLA | 1 天 |
| 权威行情表 | 否 |
| 可估值 | 否 |
| 状态 | ok |
| 行数 | 740,828 |
| 列数 | 11 |

## 单位

| 列 | 单位 |
|---|---|
| `pct_chg` | 百分比 |
| `vol` | 万股 |
| `amount` | 万元 |

## 注意事项

- vol 单位是万股（与股票日线的手不同）；点位列为无量纲指数点

## 相关表

[`idx_sw_daily`](idx_sw_daily.md)

## 列清单（11 列，有注释 11 列）

| # | 列 | 类型 | 注释 |
|---:|---|---|---|
| 1 | `ts_code` | `String` | source=tushare ci_daily; desc=指数代码 |
| 2 | `trade_date` | `Date` | source=tushare ci_daily; desc=交易日期 |
| 3 | `open` | `Float64` | unit=dimensionless; source=tushare ci_daily; desc=开盘点位 |
| 4 | `low` | `Float64` | unit=dimensionless; source=tushare ci_daily; desc=最低点位 |
| 5 | `high` | `Float64` | unit=dimensionless; source=tushare ci_daily; desc=最高点位 |
| 6 | `close` | `Float64` | unit=dimensionless; source=tushare ci_daily; desc=收盘点位 |
| 7 | `pre_close` | `Float64` | unit=dimensionless; source=tushare ci_daily; desc=昨日收盘点位 |
| 8 | `change` | `Float64` | unit=dimensionless; source=tushare ci_daily; desc=涨跌点位 |
| 9 | `pct_chg` | `Float64` | unit=percent (%); source=tushare ci_daily; desc=涨跌幅 |
| 10 | `vol` | `Float64` | unit=万股; source=tushare ci_daily; desc=成交量（万股） |
| 11 | `amount` | `Float64` | unit=万元 (ten-thousand CNY); source=tushare ci_daily; desc=成交额（万元） |
