# macro_cn_gdp

GDP 季度数据（全量快照）

| 项 | 值 |
|---|---|
| 领域 | `macro` |
| 资产类别 | `macro` |
| 粒度 | 季度 |
| 主键 | `quarter` |
| 日期列 | —（快照/无日期列） |
| 数据水位 | — |
| 新鲜度 SLA | 100 天 |
| 权威行情表 | 否 |
| 可估值 | 否 |
| 状态 | 快照 |
| 行数 | 179 |
| 列数 | 9 |

## 单位

| 列 | 单位 |
|---|---|
| `gdp` | 亿元 |
| `pi` | 亿元 |
| `si` | 亿元 |
| `ti` | 亿元 |
| `gdp_yoy` | 百分比 |

## 注意事项

- quarter 为季度键，无日期列；季度发布，SLA 放宽

## 相关表

[`macro_cn_cpi`](macro_cn_cpi.md), [`macro_cn_ppi`](macro_cn_ppi.md)

## 列清单（9 列，有注释 9 列）

| # | 列 | 类型 | 注释 |
|---:|---|---|---|
| 1 | `quarter` | `String` | source=tushare cn_gdp; desc=季度 |
| 2 | `gdp` | `Float64` | unit=亿元; source=tushare cn_gdp; desc=GDP累计值（亿元） |
| 3 | `gdp_yoy` | `Nullable(Float64)` | unit=percent (%); source=tushare cn_gdp; desc=当季同比增速（%） |
| 4 | `pi` | `Float64` | unit=亿元; source=tushare cn_gdp; desc=第一产业累计值（亿元） |
| 5 | `pi_yoy` | `Nullable(Float64)` | unit=percent (%); source=tushare cn_gdp; desc=第一产业同比增速（%） |
| 6 | `si` | `Float64` | unit=亿元; source=tushare cn_gdp; desc=第二产业累计值（亿元） |
| 7 | `si_yoy` | `Nullable(Float64)` | unit=percent (%); source=tushare cn_gdp; desc=第二产业同比增速（%） |
| 8 | `ti` | `Float64` | unit=亿元; source=tushare cn_gdp; desc=第三产业累计值（亿元） |
| 9 | `ti_yoy` | `Nullable(Float64)` | unit=percent (%); source=tushare cn_gdp; desc=第三产业同比增速（%） |
