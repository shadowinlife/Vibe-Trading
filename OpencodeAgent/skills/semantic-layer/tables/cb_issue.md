# cb_issue

可转债发行

| 项 | 值 |
|---|---|
| 领域 | `cb` |
| 资产类别 | `cb` |
| 粒度 | 标的-公告 |
| 主键 | `ts_code`, `ann_date` |
| 日期列 | `ann_date`（Date） |
| 数据水位 | 2026-12-17（落后 -1 自然日） |
| 新鲜度 SLA | 14 天 |
| 权威行情表 | 否 |
| 可估值 | 否 |
| 状态 | ok |
| 行数 | 76 |
| 列数 | 23 |

## 单位

| 列 | 单位 |
|---|---|
| `issue_size` | 元 |
| `plan_issue_size` | 元 |
| `onl_size` | 张 |
| `offl_size` | 张 |

## 注意事项

- issue_price/shd_ration_price/shd_ration_ratio 列注释 needs_review；按 ann_date 增量

## 相关表

[`cb_basic`](cb_basic.md), [`cb_call`](cb_call.md)

## 列清单（23 列，有注释 23 列）

| # | 列 | 类型 | 注释 |
|---:|---|---|---|
| 1 | `ts_code` | `String` | source=tushare cb_issue; desc=转债代码 |
| 2 | `ann_date` | `Date` | source=tushare cb_issue; desc=发行公告日 |
| 3 | `res_ann_date` | `String` | source=tushare cb_issue; desc=发行结果公告日 |
| 4 | `plan_issue_size` | `Nullable(Float64)` | unit=yuan (CNY); source=tushare cb_issue; desc=计划发行总额（元） |
| 5 | `issue_size` | `Float64` | unit=yuan (CNY); source=tushare cb_issue; desc=发行总额（元） |
| 6 | `issue_price` | `Float64` | source=tushare cb_issue; desc=发行价格; needs_review=1 |
| 7 | `issue_type` | `String` | source=tushare cb_issue; desc=发行方式 |
| 8 | `onl_code` | `String` | source=tushare cb_issue; desc=网上申购代码 |
| 9 | `onl_name` | `String` | source=tushare cb_issue; desc=网上申购简称 |
| 10 | `onl_date` | `String` | source=tushare cb_issue; desc=网上发行日期 |
| 11 | `onl_size` | `Nullable(Float64)` | unit=张; source=tushare cb_issue; desc=网上发行总额（张） |
| 12 | `onl_pch_vol` | `Nullable(Float64)` | unit=张; source=tushare cb_issue; desc=网上发行有效申购数量（张） |
| 13 | `onl_pch_num` | `Nullable(Float64)` | source=tushare cb_issue; desc=网上发行有效申购户数 |
| 14 | `onl_pch_excess` | `Nullable(Float64)` | unit=times; source=tushare cb_issue; desc=网上发行超额认购倍数 |
| 15 | `shd_ration_code` | `String` | source=tushare cb_issue; desc=老股东配售代码 |
| 16 | `shd_ration_name` | `String` | source=tushare cb_issue; desc=老股东配售简称 |
| 17 | `shd_ration_date` | `String` | source=tushare cb_issue; desc=老股东配售日 |
| 18 | `shd_ration_record_date` | `String` | source=tushare cb_issue; desc=老股东配售股权登记日 |
| 19 | `shd_ration_pay_date` | `String` | source=tushare cb_issue; desc=老股东配售缴款日 |
| 20 | `shd_ration_price` | `Float64` | source=tushare cb_issue; desc=老股东配售价格; needs_review=1 |
| 21 | `shd_ration_ratio` | `Nullable(Float64)` | source=tushare cb_issue; desc=老股东配售比例; needs_review=1 |
| 22 | `shd_ration_size` | `Nullable(Float64)` | unit=张; source=tushare cb_issue; desc=老股东配售数量（张） |
| 23 | `offl_size` | `Nullable(Float64)` | unit=张; source=tushare cb_issue; desc=网下发行总额（张） |
