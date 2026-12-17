# cb_share

可转债转股结果

| 项 | 值 |
|---|---|
| 领域 | `cb` |
| 资产类别 | `cb` |
| 粒度 | 标的-公告-报告期 |
| 主键 | `ts_code`, `publish_date`, `end_date` |
| 日期列 | `publish_date`（Date） |
| 数据水位 | 2026-12-16（落后 0 自然日） |
| 新鲜度 SLA | 14 天 |
| 权威行情表 | 否 |
| 可估值 | 否 |
| 状态 | ok |
| 行数 | 8,813 |
| 列数 | 15 |

## 注意事项

- 日期列 publish_date（实测=ann_date）；convert_price/convert_val/convert_vol/convert_ratio 等多列注释 needs_review，单位未登记

## 相关表

[`cb_basic`](cb_basic.md), [`cb_daily`](cb_daily.md)

## 列清单（15 列，有注释 15 列）

| # | 列 | 类型 | 注释 |
|---:|---|---|---|
| 1 | `ts_code` | `String` | source=tushare cb_share; desc=债券代码 |
| 2 | `bond_short_name` | `String` | source=tushare cb_share; desc=债券简称 |
| 3 | `publish_date` | `Date` | source=tushare cb_share; desc=公告日期 |
| 4 | `end_date` | `String` | source=tushare cb_share; desc=统计截止日期 |
| 5 | `issue_size` | `Float64` | source=tushare cb_share; desc=可转债发行总额; needs_review=1 |
| 6 | `convert_price_initial` | `Float64` | source=tushare cb_share; desc=初始转换价格; needs_review=1 |
| 7 | `convert_price` | `Float64` | source=tushare cb_share; desc=本次转换价格; needs_review=1 |
| 8 | `convert_val` | `Float64` | source=tushare cb_share; desc=本次转股金额; needs_review=1 |
| 9 | `convert_vol` | `Float64` | source=tushare cb_share; desc=本次转股数量; needs_review=1 |
| 10 | `convert_ratio` | `Float64` | source=tushare cb_share; desc=本次转股比例; needs_review=1 |
| 11 | `acc_convert_val` | `Float64` | source=tushare cb_share; desc=累计转股金额; needs_review=1 |
| 12 | `acc_convert_vol` | `Float64` | source=tushare cb_share; desc=累计转股数量; needs_review=1 |
| 13 | `acc_convert_ratio` | `Float64` | source=tushare cb_share; desc=累计转股比例; needs_review=1 |
| 14 | `remain_size` | `Float64` | source=tushare cb_share; desc=可转债剩余金额; needs_review=1 |
| 15 | `total_shares` | `Float64` | source=tushare cb_share; desc=转股后总股本; needs_review=1 |
