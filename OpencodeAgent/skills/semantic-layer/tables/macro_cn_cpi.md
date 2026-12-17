# macro_cn_cpi

CPI 月度数据（价格指数，同比口径）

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
| 行数 | 515 |
| 列数 | 13 |

## 单位

| 列 | 单位 |
|---|---|
| `nt_yoy` | 百分比 |
| `nt_mom` | 百分比 |
| `town_yoy` | 百分比 |
| `cnt_yoy` | 百分比 |

## 注意事项

- month 为月度键，无日期列；nt_val/nt_accu 等指数值列注释 needs_review

## 相关表

[`macro_cn_ppi`](macro_cn_ppi.md), [`macro_cn_gdp`](macro_cn_gdp.md)

## 列清单（13 列，有注释 13 列）

| # | 列 | 类型 | 注释 |
|---:|---|---|---|
| 1 | `month` | `String` | source=tushare cn_cpi; desc=月份YYYYMM |
| 2 | `nt_val` | `Float64` | source=tushare cn_cpi; desc=全国当月值; needs_review=1 |
| 3 | `nt_yoy` | `Float64` | unit=percent (%); source=tushare cn_cpi; desc=全国同比（%） |
| 4 | `nt_mom` | `Nullable(Float64)` | unit=percent (%); source=tushare cn_cpi; desc=全国环比（%） |
| 5 | `nt_accu` | `Nullable(Float64)` | source=tushare cn_cpi; desc=全国累计值; needs_review=1 |
| 6 | `town_val` | `Nullable(Float64)` | source=tushare cn_cpi; desc=城市当月值; needs_review=1 |
| 7 | `town_yoy` | `Nullable(Float64)` | unit=percent (%); source=tushare cn_cpi; desc=城市同比（%） |
| 8 | `town_mom` | `Nullable(Float64)` | unit=percent (%); source=tushare cn_cpi; desc=城市环比（%） |
| 9 | `town_accu` | `Nullable(Float64)` | source=tushare cn_cpi; desc=城市累计值; needs_review=1 |
| 10 | `cnt_val` | `Nullable(Float64)` | source=tushare cn_cpi; desc=农村当月值; needs_review=1 |
| 11 | `cnt_yoy` | `Nullable(Float64)` | unit=percent (%); source=tushare cn_cpi; desc=农村同比（%） |
| 12 | `cnt_mom` | `Nullable(Float64)` | unit=percent (%); source=tushare cn_cpi; desc=农村环比（%） |
| 13 | `cnt_accu` | `Nullable(Float64)` | source=tushare cn_cpi; desc=农村累计值; needs_review=1 |
