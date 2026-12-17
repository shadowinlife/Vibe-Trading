# macro_shibor_quote

Shibor 报价行明细（date+bank）

| 项 | 值 |
|---|---|
| 领域 | `macro` |
| 资产类别 | `macro` |
| 粒度 | 日期-报价行 |
| 主键 | `date`, `bank` |
| 日期列 | `date`（String） ⚠ String，过滤需 `toDate()` |
| 数据水位 | 2026-12-16（落后 0 自然日） |
| 新鲜度 SLA | 1 天 |
| 权威行情表 | 否 |
| 可估值 | 否 |
| 状态 | ok |
| 行数 | 30,073 |
| 列数 | 18 |

## 单位

| 列 | 单位 |
|---|---|
| `on_b` | 百分比 |
| `on_a` | 百分比 |
| `1w_b` | 百分比 |
| `1w_a` | 百分比 |

## 注意事项

- date 为 String（YYYYMMDD）；pk 含 bank

## 相关表

[`macro_shibor`](macro_shibor.md)

## 列清单（18 列，有注释 18 列）

| # | 列 | 类型 | 注释 |
|---:|---|---|---|
| 1 | `date` | `String` | source=tushare shibor_quote; desc=日期 |
| 2 | `bank` | `String` | source=tushare shibor_quote; desc=报价银行 |
| 3 | `on_b` | `Float64` | unit=percent (%); source=tushare shibor_quote; desc=隔夜_Bid |
| 4 | `on_a` | `Float64` | unit=percent (%); source=tushare shibor_quote; desc=隔夜_Ask |
| 5 | `1w_b` | `Float64` | unit=percent (%); source=tushare shibor_quote; desc=1周_Bid |
| 6 | `1w_a` | `Float64` | unit=percent (%); source=tushare shibor_quote; desc=1周_Ask |
| 7 | `2w_b` | `Float64` | unit=percent (%); source=tushare shibor_quote; desc=2周_Bid |
| 8 | `2w_a` | `Float64` | unit=percent (%); source=tushare shibor_quote; desc=2周_Ask |
| 9 | `1m_b` | `Float64` | unit=percent (%); source=tushare shibor_quote; desc=1月_Bid |
| 10 | `1m_a` | `Float64` | unit=percent (%); source=tushare shibor_quote; desc=1月_Ask |
| 11 | `3m_b` | `Float64` | unit=percent (%); source=tushare shibor_quote; desc=3月_Bid |
| 12 | `3m_a` | `Float64` | unit=percent (%); source=tushare shibor_quote; desc=3月_Ask |
| 13 | `6m_b` | `Float64` | unit=percent (%); source=tushare shibor_quote; desc=6月_Bid |
| 14 | `6m_a` | `Float64` | unit=percent (%); source=tushare shibor_quote; desc=6月_Ask |
| 15 | `9m_b` | `Float64` | unit=percent (%); source=tushare shibor_quote; desc=9月_Bid |
| 16 | `9m_a` | `Float64` | unit=percent (%); source=tushare shibor_quote; desc=9月_Ask |
| 17 | `1y_b` | `Float64` | unit=percent (%); source=tushare shibor_quote; desc=1年_Bid |
| 18 | `1y_a` | `Float64` | unit=percent (%); source=tushare shibor_quote; desc=1年_Ask |
