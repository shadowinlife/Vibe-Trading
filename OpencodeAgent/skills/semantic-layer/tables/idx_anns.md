# idx_anns

指数公司公告（文本）

| 项 | 值 |
|---|---|
| 领域 | `index` |
| 资产类别 | `index` |
| 粒度 | 公告日-标题 |
| 主键 | `ann_date`, `title` |
| 日期列 | `ann_date`（Date） |
| 数据水位 | 2026-12-11（落后 5 自然日） |
| 新鲜度 SLA | 14 天 |
| 权威行情表 | 否 |
| 可估值 | 否 |
| 状态 | ok |
| 行数 | 336 |
| 列数 | 5 |

## 相关表

[`idx_info`](idx_info.md)

## 列清单（5 列，有注释 5 列）

| # | 列 | 类型 | 注释 |
|---:|---|---|---|
| 1 | `ann_date` | `Date` | source=tushare idx_anns; desc=公告日期 |
| 2 | `title` | `String` | source=tushare idx_anns; desc=标题 |
| 3 | `url` | `String` | source=tushare idx_anns; desc=链接 |
| 4 | `source` | `String` | source=tushare idx_anns; desc=来源 |
| 5 | `type` | `String` | source=tushare idx_anns; desc=类型(指数发布、指数修订、指数更名、其他） |
