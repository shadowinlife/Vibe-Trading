# macro_cn_m

货币供应量月度（M0/M1/M2）

| 项 | 值 |
|---|---|
| 领域 | `macro` |
| 资产类别 | `macro` |
| 粒度 | 月 |
| 主键 | `month` |
| 日期列 | —（快照/无日期列） |
| 数据水位 | — |
| 新鲜度 SLA | 40 天 |
| 权威行情表 | 否 |
| 可估值 | 否 |
| 状态 | 快照 |
| 行数 | 587 |
| 列数 | 10 |

## 单位

| 列 | 单位 |
|---|---|
| `m0` | 亿元 |
| `m1` | 亿元 |
| `m2` | 亿元 |
| `m1_yoy` | 百分比 |
| `m2_yoy` | 百分比 |

## 注意事项

- month 为月度键，无日期列；余额亿元

## 相关表

[`macro_sf_month`](macro_sf_month.md), [`macro_cn_gdp`](macro_cn_gdp.md)

## 列清单（10 列，有注释 10 列）

| # | 列 | 类型 | 注释 |
|---:|---|---|---|
| 1 | `month` | `String` | source=tushare cn_m; desc=月份YYYYMM |
| 2 | `m0` | `Float64` | unit=亿元; source=tushare cn_m; desc=M0（亿元） |
| 3 | `m0_yoy` | `Nullable(Float64)` | unit=percent (%); source=tushare cn_m; desc=M0同比（%） |
| 4 | `m0_mom` | `Nullable(Float64)` | unit=percent (%); source=tushare cn_m; desc=M0环比（%） |
| 5 | `m1` | `Float64` | unit=亿元; source=tushare cn_m; desc=M1（亿元） |
| 6 | `m1_yoy` | `Nullable(Float64)` | unit=percent (%); source=tushare cn_m; desc=M1同比（%） |
| 7 | `m1_mom` | `Nullable(Float64)` | unit=percent (%); source=tushare cn_m; desc=M1环比（%） |
| 8 | `m2` | `Nullable(Float64)` | unit=亿元; source=tushare cn_m; desc=M2（亿元） |
| 9 | `m2_yoy` | `Nullable(Float64)` | unit=percent (%); source=tushare cn_m; desc=M2同比（%） |
| 10 | `m2_mom` | `Nullable(Float64)` | unit=percent (%); source=tushare cn_m; desc=M2环比（%） |
