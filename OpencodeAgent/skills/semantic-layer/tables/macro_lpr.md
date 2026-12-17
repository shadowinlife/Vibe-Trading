# macro_lpr

LPR 贷款基础利率（每月 20 日发布，平日为空属正常）

| 项 | 值 |
|---|---|
| 领域 | `macro` |
| 资产类别 | `macro` |
| 粒度 | 日期 |
| 主键 | `date` |
| 日期列 | `date`（String） ⚠ String，过滤需 `toDate()` |
| 数据水位 | 2026-11-20（落后 26 自然日） |
| 新鲜度 SLA | 35 天 |
| 权威行情表 | 否 |
| 可估值 | 否 |
| 状态 | ok |
| 行数 | 1,458 |
| 列数 | 3 |

## 单位

| 列 | 单位 |
|---|---|
| `1y` | 百分比 |
| `5y` | 百分比 |

## 注意事项

- date 为 String（YYYYMMDD）；月度发布，SLA 放宽到 35 天避免误判停更

## 相关表

[`macro_shibor`](macro_shibor.md)

## 列清单（3 列，有注释 3 列）

| # | 列 | 类型 | 注释 |
|---:|---|---|---|
| 1 | `date` | `String` | source=tushare shibor_lpr; desc=日期 |
| 2 | `1y` | `Float64` | unit=percent (%); source=tushare shibor_lpr; desc=1年贷款利率 |
| 3 | `5y` | `Float64` | unit=percent (%); source=tushare shibor_lpr; desc=5年贷款利率 |
