# macro_wz_index

温州民间借贷利率（date 维度）

| 项 | 值 |
|---|---|
| 领域 | `macro` |
| 资产类别 | `macro` |
| 粒度 | 日期 |
| 主键 | `date` |
| 日期列 | `date`（String） ⚠ String，过滤需 `toDate()` |
| 数据水位 | 2026-12-15（落后 1 自然日） |
| 新鲜度 SLA | 1 天 |
| 权威行情表 | 否 |
| 可估值 | 否 |
| 状态 | ok |
| 行数 | 1,497 |
| 列数 | 13 |

## 单位

| 列 | 单位 |
|---|---|
| `comp_rate` | 百分比 |
| `center_rate` | 百分比 |
| `micro_rate` | 百分比 |

## 注意事项

- date 为 String（YYYYMMDD）

## 相关表

[`macro_shibor`](macro_shibor.md)

## 列清单（13 列，有注释 13 列）

| # | 列 | 类型 | 注释 |
|---:|---|---|---|
| 1 | `date` | `String` | source=tushare wz_index; desc=日期 |
| 2 | `comp_rate` | `Float64` | unit=percent (%); source=tushare wz_index; desc=温州民间融资综合利率指数 (%，下同) |
| 3 | `center_rate` | `String` | unit=percent (%); source=tushare wz_index; desc=民间借贷服务中心利率 |
| 4 | `micro_rate` | `String` | unit=percent (%); source=tushare wz_index; desc=小额贷款公司放款利率 |
| 5 | `cm_rate` | `String` | unit=percent (%); source=tushare wz_index; desc=民间资本管理公司融资价格 |
| 6 | `sdb_rate` | `Float64` | unit=percent (%); source=tushare wz_index; desc=社会直接借贷利率 |
| 7 | `om_rate` | `String` | unit=percent (%); source=tushare wz_index; desc=其他市场主体利率 |
| 8 | `aa_rate` | `String` | unit=percent (%); source=tushare wz_index; desc=农村互助会互助金费率 |
| 9 | `m1_rate` | `Float64` | unit=percent (%); source=tushare wz_index; desc=温州地区民间借贷分期限利率（一月期） |
| 10 | `m3_rate` | `Float64` | unit=percent (%); source=tushare wz_index; desc=温州地区民间借贷分期限利率（三月期） |
| 11 | `m6_rate` | `Float64` | unit=percent (%); source=tushare wz_index; desc=温州地区民间借贷分期限利率（六月期） |
| 12 | `m12_rate` | `Float64` | unit=percent (%); source=tushare wz_index; desc=温州地区民间借贷分期限利率（一年期） |
| 13 | `long_rate` | `Float64` | unit=percent (%); source=tushare wz_index; desc=温州地区民间借贷分期限利率（长期） |
