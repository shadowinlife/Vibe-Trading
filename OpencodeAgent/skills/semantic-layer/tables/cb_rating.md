# cb_rating

可转债评级（ts_code 驱动，universe=cb_basic，周日影子刷新）

| 项 | 值 |
|---|---|
| 领域 | `cb` |
| 资产类别 | `cb` |
| 粒度 | 标的-公告-评级机构 |
| 主键 | `ts_code`, `ann_date`, `rating_com_name` |
| 日期列 | `ann_date`（String） ⚠ String，过滤需 `toDate()` |
| 数据水位 | 2026-12-16（落后 0 自然日） |
| 新鲜度 SLA | 30 天 |
| 权威行情表 | 否 |
| 可估值 | 否 |
| 状态 | ok |
| 行数 | 5,069 |
| 列数 | 8 |

## 注意事项

- ann_date 为 String；pk 含 rating_com_name

## 相关表

[`cb_basic`](cb_basic.md), [`cb_top10_holders`](cb_top10_holders.md)

## 列清单（8 列，有注释 8 列）

| # | 列 | 类型 | 注释 |
|---:|---|---|---|
| 1 | `ts_code` | `String` | source=tushare cb_rating; desc=转债代码 |
| 2 | `ann_date` | `String` | source=tushare cb_rating; desc=评级发布日期 |
| 3 | `rating_date` | `String` | source=tushare cb_rating; desc=评级日期 |
| 4 | `rating_com_name` | `String` | source=tushare cb_rating; desc=评级机构 |
| 5 | `rating_way` | `String` | source=tushare cb_rating; desc=评级方式 |
| 6 | `rating_type` | `String` | source=tushare cb_rating; desc=评级类别 |
| 7 | `rating` | `String` | source=tushare cb_rating; desc=信用等级 |
| 8 | `rating_outlook` | `String` | source=tushare cb_rating; desc=评级展望 |
