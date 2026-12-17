# macro_shibor

Shibor 利率（date 维度）

| 项 | 值 |
|---|---|
| 领域 | `macro` |
| 资产类别 | `macro` |
| 粒度 | 日期 |
| 主键 | `date` |
| 日期列 | `date`（String） ⚠ String，过滤需 `toDate()` |
| 数据水位 | 2026-12-16（落后 0 自然日） |
| 新鲜度 SLA | 1 天 |
| 权威行情表 | 否 |
| 可估值 | 否 |
| 状态 | ok |
| 行数 | 4,117 |
| 列数 | 9 |

## 单位

| 列 | 单位 |
|---|---|
| `on` | 百分比 |
| `1w` | 百分比 |
| `1m` | 百分比 |
| `1y` | 百分比 |

## 注意事项

- date 为 String（YYYYMMDD），过滤需 toDate()

## 相关表

[`macro_shibor_quote`](macro_shibor_quote.md), [`macro_lpr`](macro_lpr.md)

## 列清单（9 列，有注释 9 列）

| # | 列 | 类型 | 注释 |
|---:|---|---|---|
| 1 | `date` | `String` | source=tushare shibor; desc=日期 |
| 2 | `on` | `Float64` | unit=percent (%); source=tushare shibor; desc=隔夜 |
| 3 | `1w` | `Float64` | unit=percent (%); source=tushare shibor; desc=1周 |
| 4 | `2w` | `Float64` | unit=percent (%); source=tushare shibor; desc=2周 |
| 5 | `1m` | `Float64` | unit=percent (%); source=tushare shibor; desc=1个月 |
| 6 | `3m` | `Float64` | unit=percent (%); source=tushare shibor; desc=3个月 |
| 7 | `6m` | `Float64` | unit=percent (%); source=tushare shibor; desc=6个月 |
| 8 | `9m` | `Float64` | unit=percent (%); source=tushare shibor; desc=9个月 |
| 9 | `1y` | `Float64` | unit=percent (%); source=tushare shibor; desc=1年 |
