# macro_cn_ppi

PPI 月度数据（价格指数，同比口径）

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
| 行数 | 422 |
| 列数 | 31 |

## 单位

| 列 | 单位 |
|---|---|
| `ppi_yoy` | 百分比 |
| `ppi_mp_yoy` | 百分比 |
| `ppi_cg_yoy` | 百分比 |

## 注意事项

- month 为月度键，无日期列

## 相关表

[`macro_cn_cpi`](macro_cn_cpi.md), [`macro_cn_gdp`](macro_cn_gdp.md)

## 列清单（31 列，有注释 31 列）

| # | 列 | 类型 | 注释 |
|---:|---|---|---|
| 1 | `month` | `String` | source=tushare cn_ppi; desc=月份YYYYMM |
| 2 | `ppi_yoy` | `Nullable(Float64)` | unit=percent (%); source=tushare cn_ppi; desc=PPI：全部工业品：当月同比 |
| 3 | `ppi_mp_yoy` | `Nullable(Float64)` | unit=percent (%); source=tushare cn_ppi; desc=PPI：生产资料：当月同比 |
| 4 | `ppi_mp_qm_yoy` | `Nullable(Float64)` | unit=percent (%); source=tushare cn_ppi; desc=PPI：生产资料：采掘业：当月同比 |
| 5 | `ppi_mp_rm_yoy` | `Nullable(Float64)` | unit=percent (%); source=tushare cn_ppi; desc=PPI：生产资料：原料业：当月同比 |
| 6 | `ppi_mp_p_yoy` | `Nullable(Float64)` | unit=percent (%); source=tushare cn_ppi; desc=PPI：生产资料：加工业：当月同比 |
| 7 | `ppi_cg_yoy` | `Nullable(Float64)` | unit=percent (%); source=tushare cn_ppi; desc=PPI：生活资料：当月同比 |
| 8 | `ppi_cg_f_yoy` | `Nullable(Float64)` | unit=percent (%); source=tushare cn_ppi; desc=PPI：生活资料：食品类：当月同比 |
| 9 | `ppi_cg_c_yoy` | `Nullable(Float64)` | unit=percent (%); source=tushare cn_ppi; desc=PPI：生活资料：衣着类：当月同比 |
| 10 | `ppi_cg_adu_yoy` | `Nullable(Float64)` | unit=percent (%); source=tushare cn_ppi; desc=PPI：生活资料：一般日用品类：当月同比 |
| 11 | `ppi_cg_dcg_yoy` | `Nullable(Float64)` | unit=percent (%); source=tushare cn_ppi; desc=PPI：生活资料：耐用消费品类：当月同比 |
| 12 | `ppi_mom` | `Nullable(Float64)` | unit=percent (%); source=tushare cn_ppi; desc=PPI：全部工业品：环比 |
| 13 | `ppi_mp_mom` | `Nullable(Float64)` | unit=percent (%); source=tushare cn_ppi; desc=PPI：生产资料：环比 |
| 14 | `ppi_mp_qm_mom` | `Nullable(Float64)` | unit=percent (%); source=tushare cn_ppi; desc=PPI：生产资料：采掘业：环比 |
| 15 | `ppi_mp_rm_mom` | `Nullable(Float64)` | unit=percent (%); source=tushare cn_ppi; desc=PPI：生产资料：原料业：环比 |
| 16 | `ppi_mp_p_mom` | `Nullable(Float64)` | unit=percent (%); source=tushare cn_ppi; desc=PPI：生产资料：加工业：环比 |
| 17 | `ppi_cg_mom` | `Nullable(Float64)` | unit=percent (%); source=tushare cn_ppi; desc=PPI：生活资料：环比 |
| 18 | `ppi_cg_f_mom` | `Nullable(Float64)` | unit=percent (%); source=tushare cn_ppi; desc=PPI：生活资料：食品类：环比 |
| 19 | `ppi_cg_c_mom` | `Nullable(Float64)` | unit=percent (%); source=tushare cn_ppi; desc=PPI：生活资料：衣着类：环比 |
| 20 | `ppi_cg_adu_mom` | `Nullable(Float64)` | unit=percent (%); source=tushare cn_ppi; desc=PPI：生活资料：一般日用品类：环比 |
| 21 | `ppi_cg_dcg_mom` | `Nullable(Float64)` | unit=percent (%); source=tushare cn_ppi; desc=PPI：生活资料：耐用消费品类：环比 |
| 22 | `ppi_accu` | `Nullable(Float64)` | unit=percent (%); source=tushare cn_ppi; desc=PPI：全部工业品：累计同比 |
| 23 | `ppi_mp_accu` | `Nullable(Float64)` | unit=percent (%); source=tushare cn_ppi; desc=PPI：生产资料：累计同比 |
| 24 | `ppi_mp_qm_accu` | `Nullable(Float64)` | unit=percent (%); source=tushare cn_ppi; desc=PPI：生产资料：采掘业：累计同比 |
| 25 | `ppi_mp_rm_accu` | `Nullable(Float64)` | unit=percent (%); source=tushare cn_ppi; desc=PPI：生产资料：原料业：累计同比 |
| 26 | `ppi_mp_p_accu` | `Nullable(Float64)` | unit=percent (%); source=tushare cn_ppi; desc=PPI：生产资料：加工业：累计同比 |
| 27 | `ppi_cg_accu` | `Nullable(Float64)` | unit=percent (%); source=tushare cn_ppi; desc=PPI：生活资料：累计同比 |
| 28 | `ppi_cg_f_accu` | `Nullable(Float64)` | unit=percent (%); source=tushare cn_ppi; desc=PPI：生活资料：食品类：累计同比 |
| 29 | `ppi_cg_c_accu` | `Nullable(Float64)` | unit=percent (%); source=tushare cn_ppi; desc=PPI：生活资料：衣着类：累计同比 |
| 30 | `ppi_cg_adu_accu` | `Nullable(Float64)` | unit=percent (%); source=tushare cn_ppi; desc=PPI：生活资料：一般日用品类：累计同比 |
| 31 | `ppi_cg_dcg_accu` | `Nullable(Float64)` | unit=percent (%); source=tushare cn_ppi; desc=PPI：生活资料：耐用消费品类：累计同比 |
