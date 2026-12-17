# dim_etf_index_map

ETF→跟踪指数映射（seed：9 条已核验 + benchmark 文本匹配），ETF↔指数换算第一站

| 项 | 值 |
|---|---|
| 领域 | `fund` |
| 资产类别 | `fund` |
| 粒度 | ETF-指数映射 |
| 主键 | `etf_code` |
| 日期列 | —（快照/无日期列） |
| 数据水位 | — |
| 新鲜度 SLA | 30 天 |
| 权威行情表 | 否 |
| 可估值 | 否 |
| 状态 | 快照 |
| 行数 | 838 |
| 列数 | 4 |

## 注意事项

- seed 维护，引擎不采集；confidence 标注匹配置信度，低置信需与 etf_index（上游官方）交叉核验

## 相关表

[`etf_index`](etf_index.md), [`fund_benchmark`](fund_benchmark.md)

## 列清单（4 列，有注释 0 列）

| # | 列 | 类型 | 注释 |
|---:|---|---|---|
| 1 | `etf_code` | `String` | — |
| 2 | `index_code` | `String` | — |
| 3 | `match_method` | `LowCardinality(String)` | — |
| 4 | `confidence` | `Float64` | — |

> 本表列注释未登记。单位/口径以 `RULES.md` R7 为准，仍不确定时在结论中标注「单位未登记」。
