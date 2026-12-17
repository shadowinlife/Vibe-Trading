---
title: ClickHouse 数据源与语义层研究档案
description: F5（ClickHouse A 股数据源 + 语义层 Phase 0-2）的研究与决策文档导航。触发词：ClickHouse、语义层、A 股数据源、ch_query、DDL、单位换算、同步管道。
type: reference
status: active
created: 2026-08-12
updated: 2026-12-16
tags: [clickhouse, data-source, semantic-layer]
related: [../features/f5-clickhouse-data-source.md, ../branch/MYMAIN_DIVERGENCE.md]
---

# ClickHouse 研究档案

> F5 的全部研究/决策文档。功能现状（能力、验证基线、上游关系）见
> [功能卡 F5](../features/f5-clickhouse-data-source.md)；本目录是研究与决策证据。

## 阅读顺序

| 序 | 文档 | 内容 | 何时读 |
|---|---|---|---|
| 1 | [CLICKHOUSE_SEMANTIC_LAYER_REPORT.md](CLICKHOUSE_SEMANTIC_LAYER_REPORT.md) | **中文决策报告**：分层混合 + 语义下沉数据库的结论与理由 | 先要结论 |
| 2 | [CLICKHOUSE_SEMANTIC_LAYER_RESEARCH.md](CLICKHOUSE_SEMANTIC_LAYER_RESEARCH.md) | 英文正式调研（出处链接/架构图/数据流/场景决策示例） | 要证据与出处 |
| 3 | [CLICKHOUSE_ITERATION_PLAN.md](CLICKHOUSE_ITERATION_PLAN.md) | 迭代计划：Phase 0 地基 → Phase 1 主通道 → Phase 2 灵活性通道 → **Phase 3 可选演进（未启动）** | 要落地路线/查 Phase 3 |
| 4 | [LOCAL_FIRST_DATA_ACCESS.md](LOCAL_FIRST_DATA_ACCESS.md) | 本地数据优先主矩阵：全部读取路径、实时联邦契约、补缺 backlog、L0-L5 迭代与证据 | 补数据源/审查公共源依赖时 |
| 5 | [CLICKHOUSE_SYNC_DIAGNOSIS.md](CLICKHOUSE_SYNC_DIAGNOSIS.md) | 同步管道诊断与修复全程记录 | 同步管道出问题时 |

关键裁决（R1，2026-08-12）：不引入官方 mcp-clickhouse 作主接口（UInt64 损坏 #111 /
readonly 可击穿 #131 / 无结果上限）；语义下沉数据库（DDL 入仓库 + 列 COMMENT +
llm_role 只读用户）+ 领域工具层为主通道 + sqlglot 守卫的受约束 SQL 逃生舱。

## 代码与生成物（现行入口）

> 以下为 2026-12-16 起的**现行入口**（139 表 / 14 域：market / moneyflow / margin / board / sector / index / finance / holder / fund / cb / macro / basic / cross / ops）；本目录的 REPORT / RESEARCH / ITERATION_PLAN 是决策历史，不再逐表维护。

| 路径 | 作用 | 何时读 |
|---|---|---|
| `schema/clickhouse/metadata.json` | 生产库结构快照（139 表 / 2401 列 / 有注释 1380 / 约 4.905 亿行 / 水位 2026-12-16），生成器输入 | 确认某表/列是否存在 |
| `schema/clickhouse/catalog/catalog.yaml` | 139 表语义契约（14 域 / grain / primary_key / date_column / asset_class / valuation / units / caveats / examples / related） | 写 SQL 前查表归属与口径 |
| `schema/clickhouse/catalog/rules.md` | R1–R8 判定规则：资产类别路由、ETF→指数、估值回退、空结果分诊、陈旧标注 | 遇到选表/口径歧义 |
| `tools/clickhouse_export_metadata.py` | 从生产实库导出 `metadata.json`（自包含 HTTP，合并 `comments.yaml` 注释，仓库内可复跑） | 库结构变化后刷新快照 |
| `tools/gen_semantic_layer.py` | 从 metadata + catalog 生成 agent 文档（幂等） | 改了契约或库结构后重生成 |
| `tools/ci_semantic_layer_gate.py` | 一致性门禁（表/列/链接漂移即失败） | CI 或改完契约后 |
| `OpencodeAgent/skills/semantic-layer/` | agent 消费入口：`INDEX.md` + 139 篇表文档（14 域）+ `RULES.md` | agent 运行时检索 |

更新顺序：刷新 `metadata.json`（`tools/clickhouse_export_metadata.py`）→ 改 `catalog.yaml` / `rules.md` → 跑生成器 → 跑门禁 → 提交生成物。

## 口径红线（写 SQL 前先核；权威在 `schema/clickhouse/comments.yaml`）

1. **资金流三套单位**：`stk_moneyflow` / `stk_moneyflow_dc` / `stk_moneyflow_ths` 金额 = **万元**；`stk_moneyflow_ind_dc` = **元**；`stk_moneyflow_ind_ths` / `stk_moneyflow_cnt_ths` = **亿元**；`stk_moneyflow_hsgt` 北向/南向 = **百万元**（2024-08-19 起 `north_money` 等为成交额语义，不是净流入）；`stk_hsgt_top10` / `stk_ggt_top10` = 元。
2. `stk_weekly` / `stk_monthly` 的 `pct_chg` 是**原始小数**（×100 得 %），不是百分数。
3. 5 表列名是 `pct_chg` 不是 `pct_change`：`idx_daily_dc`、`idx_factor_pro`、`idx_quote_dc`、`stk_moneyflow_ths`、`stk_top_list`。
4. `stk_nineturn.trade_date` 是 `Date` + 月分区（原误建 String），主键含 `freq`。
5. `idx_weight` 以 `index_code` 驱动（2026-12 起 API 强制）；股票指数权重**仅月末发布**，CSI H 系（债券/策略）仍日频；约 1.1 亿行。
6. `fin_disclosure_date` 按季度批量发布（SLA 90 天，非日更）；`macro_slb_len` 上游停更于 2025-07-25（历史导入后转 seed）。
