# macro_cn_pmi

PMI 月度（59 列）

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
| 行数 | 263 |
| 列数 | 59 |

## 注意事项

- month 为月度键，无日期列；PMI 各列为无量纲指数值（50 为荣枯线）

## 相关表

[`macro_cn_gdp`](macro_cn_gdp.md), [`macro_cn_cpi`](macro_cn_cpi.md)

## 列清单（59 列，有注释 59 列）

| # | 列 | 类型 | 注释 |
|---:|---|---|---|
| 1 | `month` | `String` | source=tushare cn_pmi; desc=月份YYYYMM |
| 2 | `pmi010000` | `Float64` | unit=dimensionless; source=tushare cn_pmi; desc=制造业PMI |
| 3 | `pmi010100` | `Nullable(Float64)` | unit=dimensionless; source=tushare cn_pmi; desc=制造业PMI:企业规模/大型企业 |
| 4 | `pmi010200` | `Nullable(Float64)` | unit=dimensionless; source=tushare cn_pmi; desc=制造业PMI:企业规模/中型企业 |
| 5 | `pmi010300` | `Nullable(Float64)` | unit=dimensionless; source=tushare cn_pmi; desc=制造业PMI:企业规模/小型企业 |
| 6 | `pmi010400` | `Float64` | unit=dimensionless; source=tushare cn_pmi; desc=制造业PMI:构成指数/生产指数 |
| 7 | `pmi010401` | `Nullable(Float64)` | unit=dimensionless; source=tushare cn_pmi; desc=制造业PMI:构成指数/生产指数:企业规模/大型企业 |
| 8 | `pmi010402` | `Nullable(Float64)` | unit=dimensionless; source=tushare cn_pmi; desc=制造业PMI:构成指数/生产指数:企业规模/中型企业 |
| 9 | `pmi010403` | `Nullable(Float64)` | unit=dimensionless; source=tushare cn_pmi; desc=制造业PMI:构成指数/生产指数:企业规模/小型企业 |
| 10 | `pmi010500` | `Float64` | unit=dimensionless; source=tushare cn_pmi; desc=制造业PMI:构成指数/新订单指数 |
| 11 | `pmi010501` | `Nullable(Float64)` | unit=dimensionless; source=tushare cn_pmi; desc=制造业PMI:构成指数/新订单指数:企业规模/大型企业 |
| 12 | `pmi010502` | `Nullable(Float64)` | unit=dimensionless; source=tushare cn_pmi; desc=制造业PMI:构成指数/新订单指数:企业规模/中型企业 |
| 13 | `pmi010503` | `Nullable(Float64)` | unit=dimensionless; source=tushare cn_pmi; desc=制造业PMI:构成指数/新订单指数:企业规模/小型企业 |
| 14 | `pmi010600` | `Float64` | unit=dimensionless; source=tushare cn_pmi; desc=制造业PMI:构成指数/供应商配送时间指数 |
| 15 | `pmi010601` | `Nullable(Float64)` | unit=dimensionless; source=tushare cn_pmi; desc=制造业PMI:构成指数/供应商配送时间指数:企业规模/大型企业 |
| 16 | `pmi010602` | `Nullable(Float64)` | unit=dimensionless; source=tushare cn_pmi; desc=制造业PMI:构成指数/供应商配送时间指数:企业规模/中型企业 |
| 17 | `pmi010603` | `Nullable(Float64)` | unit=dimensionless; source=tushare cn_pmi; desc=制造业PMI:构成指数/供应商配送时间指数:企业规模/小型企业 |
| 18 | `pmi010700` | `Float64` | unit=dimensionless; source=tushare cn_pmi; desc=制造业PMI:构成指数/原材料库存指数 |
| 19 | `pmi010701` | `Nullable(Float64)` | unit=dimensionless; source=tushare cn_pmi; desc=制造业PMI:构成指数/原材料库存指数:企业规模/大型企业 |
| 20 | `pmi010702` | `Nullable(Float64)` | unit=dimensionless; source=tushare cn_pmi; desc=制造业PMI:构成指数/原材料库存指数:企业规模/中型企业 |
| 21 | `pmi010703` | `Nullable(Float64)` | unit=dimensionless; source=tushare cn_pmi; desc=制造业PMI:构成指数/原材料库存指数:企业规模/小型企业 |
| 22 | `pmi010800` | `Float64` | unit=dimensionless; source=tushare cn_pmi; desc=制造业PMI:构成指数/从业人员指数 |
| 23 | `pmi010801` | `Nullable(Float64)` | unit=dimensionless; source=tushare cn_pmi; desc=制造业PMI:构成指数/从业人员指数:企业规模/大型企业 |
| 24 | `pmi010802` | `Nullable(Float64)` | unit=dimensionless; source=tushare cn_pmi; desc=制造业PMI:构成指数/从业人员指数:企业规模/中型企业 |
| 25 | `pmi010803` | `Nullable(Float64)` | unit=dimensionless; source=tushare cn_pmi; desc=制造业PMI:构成指数/从业人员指数:企业规模/小型企业 |
| 26 | `pmi010900` | `Float64` | unit=dimensionless; source=tushare cn_pmi; desc=制造业PMI:其他/新出口订单 |
| 27 | `pmi011000` | `Float64` | unit=dimensionless; source=tushare cn_pmi; desc=制造业PMI:其他/进口 |
| 28 | `pmi011100` | `Float64` | unit=dimensionless; source=tushare cn_pmi; desc=制造业PMI:其他/采购量 |
| 29 | `pmi011200` | `Float64` | unit=dimensionless; source=tushare cn_pmi; desc=制造业PMI:其他/主要原材料购进价格 |
| 30 | `pmi011300` | `Nullable(Float64)` | unit=dimensionless; source=tushare cn_pmi; desc=制造业PMI:其他/出厂价格 |
| 31 | `pmi011400` | `Float64` | unit=dimensionless; source=tushare cn_pmi; desc=制造业PMI:其他/产成品库存 |
| 32 | `pmi011500` | `Float64` | unit=dimensionless; source=tushare cn_pmi; desc=制造业PMI:其他/在手订单 |
| 33 | `pmi011600` | `Nullable(Float64)` | unit=dimensionless; source=tushare cn_pmi; desc=制造业PMI:其他/生产经营活动预期 |
| 34 | `pmi011700` | `Nullable(Float64)` | unit=dimensionless; source=tushare cn_pmi; desc=制造业PMI:分行业/装备制造业 |
| 35 | `pmi011800` | `Nullable(Float64)` | unit=dimensionless; source=tushare cn_pmi; desc=制造业PMI:分行业/高技术制造业 |
| 36 | `pmi011900` | `Nullable(Float64)` | unit=dimensionless; source=tushare cn_pmi; desc=制造业PMI:分行业/基础原材料制造业 |
| 37 | `pmi020100` | `Nullable(Float64)` | unit=dimensionless; source=tushare cn_pmi; desc=非制造业PMI:商务活动 |
| 38 | `pmi020101` | `Nullable(Float64)` | unit=dimensionless; source=tushare cn_pmi; desc=非制造业PMI:商务活动:分行业/建筑业 |
| 39 | `pmi020102` | `Nullable(Float64)` | unit=dimensionless; source=tushare cn_pmi; desc=非制造业PMI:商务活动:分行业/服务业业 |
| 40 | `pmi020200` | `Nullable(Float64)` | unit=dimensionless; source=tushare cn_pmi; desc=非制造业PMI:新订单指数 |
| 41 | `pmi020201` | `Nullable(Float64)` | unit=dimensionless; source=tushare cn_pmi; desc=非制造业PMI:新订单指数:分行业/建筑业 |
| 42 | `pmi020202` | `Nullable(Float64)` | unit=dimensionless; source=tushare cn_pmi; desc=非制造业PMI:新订单指数:分行业/服务业 |
| 43 | `pmi020300` | `Nullable(Float64)` | unit=dimensionless; source=tushare cn_pmi; desc=非制造业PMI:投入品价格指数 |
| 44 | `pmi020301` | `Nullable(Float64)` | unit=dimensionless; source=tushare cn_pmi; desc=非制造业PMI:投入品价格指数:分行业/建筑业 |
| 45 | `pmi020302` | `Nullable(Float64)` | unit=dimensionless; source=tushare cn_pmi; desc=非制造业PMI:投入品价格指数:分行业/服务业 |
| 46 | `pmi020400` | `Nullable(Float64)` | unit=dimensionless; source=tushare cn_pmi; desc=非制造业PMI:销售价格指数 |
| 47 | `pmi020401` | `Nullable(Float64)` | unit=dimensionless; source=tushare cn_pmi; desc=非制造业PMI:销售价格指数:分行业/建筑业 |
| 48 | `pmi020402` | `Nullable(Float64)` | unit=dimensionless; source=tushare cn_pmi; desc=非制造业PMI:销售价格指数:分行业/服务业 |
| 49 | `pmi020500` | `Nullable(Float64)` | unit=dimensionless; source=tushare cn_pmi; desc=非制造业PMI:从业人员指数 |
| 50 | `pmi020501` | `Nullable(Float64)` | unit=dimensionless; source=tushare cn_pmi; desc=非制造业PMI:从业人员指数:分行业/建筑业 |
| 51 | `pmi020502` | `Nullable(Float64)` | unit=dimensionless; source=tushare cn_pmi; desc=非制造业PMI:从业人员指数:分行业/服务业 |
| 52 | `pmi020600` | `Nullable(Float64)` | unit=dimensionless; source=tushare cn_pmi; desc=非制造业PMI:业务活动预期指数 |
| 53 | `pmi020601` | `Nullable(Float64)` | unit=dimensionless; source=tushare cn_pmi; desc=非制造业PMI:业务活动预期指数:分行业/建筑业 |
| 54 | `pmi020602` | `Nullable(Float64)` | unit=dimensionless; source=tushare cn_pmi; desc=非制造业PMI:业务活动预期指数:分行业/服务业 |
| 55 | `pmi020700` | `Nullable(Float64)` | unit=dimensionless; source=tushare cn_pmi; desc=非制造业PMI:新出口订单 |
| 56 | `pmi020800` | `Nullable(Float64)` | unit=dimensionless; source=tushare cn_pmi; desc=非制造业PMI:在手订单 |
| 57 | `pmi020900` | `Nullable(Float64)` | unit=dimensionless; source=tushare cn_pmi; desc=非制造业PMI:存货 |
| 58 | `pmi021000` | `Nullable(Float64)` | unit=dimensionless; source=tushare cn_pmi; desc=非制造业PMI:供应商配送时间 |
| 59 | `pmi030000` | `Nullable(Float64)` | unit=dimensionless; source=tushare cn_pmi; desc=中国综合PMI:产出指数 |
