# idx_dc_concept

东财概念板块分类/热度，成分走 idx_member_daily

| 项 | 值 |
|---|---|
| 领域 | `sector` |
| 资产类别 | `board` |
| 粒度 | 概念-交易日 |
| 主键 | `theme_code`, `trade_date` |
| 日期列 | `trade_date`（Date） |
| 数据水位 | 2026-12-16（落后 0 自然日） |
| 新鲜度 SLA | 1 天 |
| 权威行情表 | 否 |
| 可估值 | 否 |
| 状态 | ok |
| 行数 | 87,107 |
| 列数 | 12 |

## 单位

| 列 | 单位 |
|---|---|
| `pct_chg` | 百分比 |

## 注意事项

- theme_code 为板块键（不是 ts_code）；hot/strength/z_t_num/main_change/lead_stock 等列注释 needs_review

## 相关表

[`idx_member_daily`](idx_member_daily.md), [`idx_daily_dc`](idx_daily_dc.md)

## 列清单（12 列，有注释 12 列）

| # | 列 | 类型 | 注释 |
|---:|---|---|---|
| 1 | `theme_code` | `String` | source=tushare dc_concept; desc=theme_code(文档描述缺失); needs_review=1 |
| 2 | `trade_date` | `Date` | source=tushare dc_concept; desc=交易日期 |
| 3 | `name` | `String` | source=tushare dc_concept; desc=概念名称 |
| 4 | `pct_chg` | `String` | unit=percent (%); source=tushare dc_concept; desc=涨跌幅 |
| 5 | `hot` | `String` | source=tushare dc_concept; desc=hot(文档描述缺失); needs_review=1 |
| 6 | `sort` | `String` | source=tushare dc_concept; desc=sort(文档描述缺失); needs_review=1 |
| 7 | `strength` | `String` | source=tushare dc_concept; desc=strength(文档描述缺失); needs_review=1 |
| 8 | `z_t_num` | `String` | source=tushare dc_concept; desc=z_t_num(文档描述缺失); needs_review=1 |
| 9 | `main_change` | `String` | source=tushare dc_concept; desc=main_change(文档描述缺失); needs_review=1 |
| 10 | `lead_stock` | `String` | source=tushare dc_concept; desc=lead_stock(文档描述缺失); needs_review=1 |
| 11 | `lead_stock_code` | `String` | source=tushare dc_concept; desc=lead_stock_code(文档描述缺失); needs_review=1 |
| 12 | `lead_stock_pct_change` | `String` | source=tushare dc_concept; desc=lead_stock_pct_change(文档描述缺失); needs_review=1 |
