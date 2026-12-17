# cb_top10_holders

可转债十大持有人（ts_code 驱动，universe=cb_basic，报告期维度）

| 项 | 值 |
|---|---|
| 领域 | `cb` |
| 资产类别 | `cb` |
| 粒度 | 标的-报告期-持有人 |
| 主键 | `ts_code`, `end_date`, `holder_name` |
| 日期列 | `end_date`（String） ⚠ String，过滤需 `toDate()` |
| 数据水位 | 2026-06-30（落后 169 自然日） |
| 新鲜度 SLA | 200 天 |
| 权威行情表 | 否 |
| 可估值 | 否 |
| 状态 | ok |
| 行数 | 34,810 |
| 列数 | 6 |

## 单位

| 列 | 单位 |
|---|---|
| `hold_amount` | 万张 |
| `hold_ratio` | 百分比 |

## 注意事项

- end_date 为 String（报告期）；pk 含 holder_name；持有量万张

## 相关表

[`cb_basic`](cb_basic.md), [`cb_rating`](cb_rating.md)

## 列清单（6 列，有注释 6 列）

| # | 列 | 类型 | 注释 |
|---:|---|---|---|
| 1 | `ts_code` | `String` | source=tushare top10_cb_holders; desc=转债代码 |
| 2 | `end_date` | `String` | source=tushare top10_cb_holders; desc=报告期 |
| 3 | `holder_rank` | `Int64` | source=tushare top10_cb_holders; desc=持有排名 |
| 4 | `holder_name` | `String` | source=tushare top10_cb_holders; desc=持有人名称 |
| 5 | `hold_amount` | `Float64` | unit=万张; source=tushare top10_cb_holders; desc=持有数量(万张) |
| 6 | `hold_ratio` | `Float64` | unit=percent (%); source=tushare top10_cb_holders; desc=持有比例(%) |
