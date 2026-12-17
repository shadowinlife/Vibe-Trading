# fin_report_rc

券商盈利预测（研报口径，report_date 维度）

| 项 | 值 |
|---|---|
| 领域 | `finance` |
| 资产类别 | `stock` |
| 粒度 | 标的-研报日-机构-季度 |
| 主键 | `ts_code`, `report_date`, `org_name`, `quarter`, `report_title` |
| 日期列 | `report_date`（Date） |
| 数据水位 | 2026-12-16（落后 0 自然日） |
| 新鲜度 SLA | 2 天 |
| 权威行情表 | 否 |
| 可估值 | 否 |
| 状态 | ok |
| 行数 | 2,012,504 |
| 列数 | 21 |

## 单位

| 列 | 单位 |
|---|---|
| `np` | 万元 |
| `op_rt` | 万元 |
| `op_pr` | 万元 |
| `tp` | 万元 |
| `eps` | 元/股 |
| `pe` | 比值 |
| `roe` | 百分比 |

## 注意事项

- 预测金额万元（与财报元不同）；max_price/min_price 列注释 needs_review
- 21:15/次日 9:15 两次更新，07:00 catchup 兜底

## 相关表

[`fin_indicator`](fin_indicator.md), [`fin_forecast`](fin_forecast.md)

## 列清单（21 列，有注释 21 列）

| # | 列 | 类型 | 注释 |
|---:|---|---|---|
| 1 | `ts_code` | `String` | source=tushare report_rc; desc=股票代码 |
| 2 | `name` | `String` | source=tushare report_rc; desc=股票名称 |
| 3 | `report_date` | `Date` | source=tushare report_rc; desc=研报日期 |
| 4 | `report_title` | `String` | source=tushare report_rc; desc=报告标题 |
| 5 | `report_type` | `String` | source=tushare report_rc; desc=报告类型 |
| 6 | `classify` | `String` | source=tushare report_rc; desc=报告分类 |
| 7 | `org_name` | `String` | source=tushare report_rc; desc=机构名称 |
| 8 | `author_name` | `String` | source=tushare report_rc; desc=作者 |
| 9 | `quarter` | `String` | source=tushare report_rc; desc=预测报告期 |
| 10 | `op_rt` | `Nullable(Float64)` | unit=万元 (ten-thousand CNY); source=tushare report_rc; desc=预测营业收入（万元） |
| 11 | `op_pr` | `Nullable(Float64)` | unit=万元 (ten-thousand CNY); source=tushare report_rc; desc=预测营业利润（万元） |
| 12 | `tp` | `Nullable(Float64)` | unit=万元 (ten-thousand CNY); source=tushare report_rc; desc=预测利润总额（万元） |
| 13 | `np` | `Nullable(Float64)` | unit=万元 (ten-thousand CNY); source=tushare report_rc; desc=预测净利润（万元） |
| 14 | `eps` | `Float64` | unit=yuan/share (元/股); source=tushare report_rc; desc=预测每股收益（元） |
| 15 | `pe` | `Nullable(Float64)` | unit=ratio; source=tushare report_rc; desc=预测市盈率 |
| 16 | `rd` | `Nullable(Float64)` | unit=percent (%); source=tushare report_rc; desc=预测股息率 |
| 17 | `roe` | `Nullable(Float64)` | unit=percent (%); source=tushare report_rc; desc=预测净资产收益率 |
| 18 | `ev_ebitda` | `Nullable(Float64)` | unit=times; source=tushare report_rc; desc=预测EV/EBITDA |
| 19 | `rating` | `String` | source=tushare report_rc; desc=卖方评级 |
| 20 | `max_price` | `Nullable(Float64)` | source=tushare report_rc; desc=预测最高目标价; needs_review=1 |
| 21 | `min_price` | `Nullable(Float64)` | source=tushare report_rc; desc=预测最低目标价; needs_review=1 |
