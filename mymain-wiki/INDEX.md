---
title: mymain-wiki 全量文档索引
description: wiki 内每份文档的一行式索引（路径 + 一句话 + 状态）。路由表未命中时在这里全文检索。触发词：索引、INDEX、全部文档、目录。
type: reference
status: active
created: 2026-08-30
updated: 2026-12-16
tags: [index]
---

# INDEX — 全量文档索引

> 每条一行：路径 — 注释 — 状态。状态语义：`active` 活文档（随分支演进）；
> `archived` 归档冻结（只读证据，内容不改）。

## 入口

- [AGENTS.md](AGENTS.md) — agent 路由与使用协议，先读 — active
- [README.md](README.md) — 人类入口（GitHub 渲染） — active

## branch/ — 分支治理

- [branch/MYMAIN_DIVERGENCE.md](branch/MYMAIN_DIVERGENCE.md) — 与上游差异权威台账：F1-F5/F7/F9（F8 已移出）、贡献队列（⑥ specialist-arch 终结；⑦ 随引擎桥线移出；⑧ FE-1 R1/R2 已合入上游销账）、验证门禁、债务 D1-D4、待办研究 R1/R2、**2026-09-27 路线裁决（纯 opencode+omo+VT MCP）与三项回退** — active
- [branch/MYMAIN_README.md](branch/MYMAIN_README.md) — 发布 changelog：基线/迭代/验证基线/ tag 约定 — active

## features/ — 迭代功能卡

- [features/README.md](features/README.md) — 功能索引与状态表 — active
- [features/f1-reflection-lessons.md](features/f1-reflection-lessons.md) — 反思课程存储（memory） — active
- [features/f2-mcp-memory-tools.md](features/f2-mcp-memory-tools.md) — MCP 记忆工具 ×5 — active
- [features/f3-backtest-reflect-hook.md](features/f3-backtest-reflect-hook.md) — 回测自动反思钩子 — active
- [features/f4-memory-guard.md](features/f4-memory-guard.md) — MemoryGuard 中间件 + 项目目录存储 — active
- [features/f5-clickhouse-data-source.md](features/f5-clickhouse-data-source.md) — ClickHouse A 股数据源 + 语义层 Phase 0-2 — active
- [features/f7-opencode-agent.md](features/f7-opencode-agent.md) — OpencodeAgent harness 层（2026-09-27 起主循环直连 VT MCP；子代理/nano-search 已回退） — active
- [features/f7-boot-cost.md](features/f7-boot-cost.md) — 冷启动耗时：项目作用域插件安装（63 MB、70-82s）的度量、根因与修复（去掉项目侧 plugin 列表后 8.75s 连上 MCP） — active
- [features/f8-engine-bridge.md](features/f8-engine-bridge.md) — opencode 引擎桥（2026-09-27 移出 mymain；**2026-10-10 线废弃封存**，opencode 桥接方式验证不可行） — archived-discarded（冻结墓碑）
- [features/f9-strategy-library-scheduling.md](features/f9-strategy-library-scheduling.md) — 策略库与调度（code/workflow 双门就绪 + 版本 CAS + 复用定时研究） — active（本地 mymain 已合入；P1 入口/状态/工具已交付）
- [features/f10-strategy-run-entry.md](features/f10-strategy-run-entry.md) — 策略运行服务入口（`/strategy-runs`、run_key、per-box、sweeper） — active
- [features/f11-state-export-import.md](features/f11-state-export-import.md) — 状态导出/导入（`vt-state-v1`、digest、原子安装、generation marker） — active
- [features/f12-rm-schedule-tools.md](features/f12-rm-schedule-tools.md) — 六个 RM 调度 MCP 工具（create/list/pause/resume/delete/retarget） — active
- [features/f13-ashare-evidence-skills.md](features/f13-ashare-evidence-skills.md) — A 股外部证据取数 skills：6 skill + 9 个零 key 脚本（年报全文/公告/处罚/调研/研报/gov.cn 政策），装到全局配置目录免疫工作区挂载 — active

## harness-evolution/ — harness 演进研究档案（2026-08-21~30）

- [harness-evolution/README.md](harness-evolution/README.md) — 导航：裁决总表 / 阅读顺序 / 未闭合线索 — active
- [harness-evolution/HARNESS_EVOLUTION_SUMMARY.md](harness-evolution/HARNESS_EVOLUTION_SUMMARY.md) — 总收口（zh；en/zh 变体同目录） — archived
- [harness-evolution/HARNESS_EVOLUTION_ROADMAP.md](harness-evolution/HARNESS_EVOLUTION_ROADMAP.md) — 28 PLAN 总表 + A/B/C/D 批执行结果 — archived
- [harness-evolution/HARNESS_EVOLUTION_CAPABILITY_AUDIT.md](harness-evolution/HARNESS_EVOLUTION_CAPABILITY_AUDIT.md) — 能力审计 v2（K/G/Q 编号、路由决策表、子代理草案） — archived
- [harness-evolution/HARNESS_EVOLUTION_RESEARCH.md](harness-evolution/HARNESS_EVOLUTION_RESEARCH.md) — 架构调研（32 框架、缓存纪律） — archived
- [harness-evolution/HARNESS_EVOLUTION_PAPERS.md](harness-evolution/HARNESS_EVOLUTION_PAPERS.md) — 论文证据索引（A-I 九类） — archived
- [harness-evolution/HARNESS_EVOLUTION_BENCHMARKS.md](harness-evolution/HARNESS_EVOLUTION_BENCHMARKS.md) — 评测基准调研 — archived
- [harness-evolution/HARNESS_EVOLUTION_TOOL_MAPPING.md](harness-evolution/HARNESS_EVOLUTION_TOOL_MAPPING.md) — 内部名 ↔ MCP 名权威映射 — archived
- [harness-evolution/HARNESS_EVOLUTION_MCP_GAP_REVIEW.md](harness-evolution/HARNESS_EVOLUTION_MCP_GAP_REVIEW.md) — MCP 面缺口评审（D3 裁决依据） — archived
- [harness-evolution/HARNESS_EVOLUTION_P0_PLAN.md](harness-evolution/HARNESS_EVOLUTION_P0_PLAN.md) — Wave 1 执行 + A 批终局 + 上游 PR 拆分（暂缓） — archived
- [harness-evolution/HARNESS_EVOLUTION_A5_A8_TEST_PLAN.md](harness-evolution/HARNESS_EVOLUTION_A5_A8_TEST_PLAN.md) — A5-A8 量化测试计划 — archived
- [harness-evolution/HARNESS_EVOLUTION_B_TEST_PLAN.md](harness-evolution/HARNESS_EVOLUTION_B_TEST_PLAN.md) — B 批预注册判据 — archived
- [harness-evolution/HARNESS_EVOLUTION_C_PLAN.md](harness-evolution/HARNESS_EVOLUTION_C_PLAN.md) — C 批计划（已回滚思路） — archived
- [harness-evolution/HARNESS_EVOLUTION_D_PLAN.md](harness-evolution/HARNESS_EVOLUTION_D_PLAN.md) — D 批试点计划 — archived
- [harness-evolution/HARNESS_EVOLUTION_D2_PLAN.md](harness-evolution/HARNESS_EVOLUTION_D2_PLAN.md) — D2 推进计划（状态机 + revision log） — archived
- [harness-evolution/HARNESS_EVOLUTION_D2_RESUME.md](harness-evolution/HARNESS_EVOLUTION_D2_RESUME.md) — D2 恢复上下文 — archived
- [harness-evolution/evals/](harness-evolution/evals/) — 研究代码与证据：tool_selection（评测基建+裁决 artifacts）、agent_eval、harness_bench、tests — archived

## clickhouse/ — ClickHouse 研究档案

- [clickhouse/README.md](clickhouse/README.md) — 导航与 R1 关键裁决 — active
- [clickhouse/CLICKHOUSE_SEMANTIC_LAYER_REPORT.md](clickhouse/CLICKHOUSE_SEMANTIC_LAYER_REPORT.md) — R1 中文决策报告 — active
- [clickhouse/CLICKHOUSE_SEMANTIC_LAYER_RESEARCH.md](clickhouse/CLICKHOUSE_SEMANTIC_LAYER_RESEARCH.md) — R1 英文调研原文 — active
- [clickhouse/CLICKHOUSE_ITERATION_PLAN.md](clickhouse/CLICKHOUSE_ITERATION_PLAN.md) — Phase 0-2 已落地 / Phase 3 未启动 — active
- [clickhouse/LOCAL_FIRST_DATA_ACCESS.md](clickhouse/LOCAL_FIRST_DATA_ACCESS.md) — 本地数据优先主矩阵：全读取路径、实时联邦、补缺 backlog 与 L0-L5 迭代 — active
- [clickhouse/CLICKHOUSE_SYNC_DIAGNOSIS.md](clickhouse/CLICKHOUSE_SYNC_DIAGNOSIS.md) — 同步停更诊断（postmortem） — active
- 代码侧现行入口（不在 wiki）：`schema/clickhouse/catalog/`（139 表 / 14 域契约 + RULES）与 `OpencodeAgent/skills/semantic-layer/`（agent 消费目录） — active

## agent-ux/ — 产品与交互研究

- [agent-ux/2026-10-27-novice-onboarding-guidance.md](agent-ux/2026-10-27-novice-onboarding-guidance.md) — 小白用户的意图引导：7 个方案（AGENTS.md / Skill / Subagent / question 工具 / hook / UI / 组合）、本分支实验证据、外部产品与论文、代价与分阶段路线 — active

## harness-migration/ — harness 迁移评估

- [harness-migration/2026-11-03-dsh-migration-assessment.md](harness-migration/2026-11-03-dsh-migration-assessment.md) — opencode+omo → DeepSeek Harness 迁移可行性：当前依赖面、dsh 能力面、逐项对照、好处/风险、G1-G3 验证门槛与分阶段建议 — active

## multitenant/ — 多租户服务化

- [multitenant/MULTI_TENANT_GAP_ANALYSIS.md](multitenant/MULTI_TENANT_GAP_ANALYSIS.md) — 多租户能力差距台账（engine-bridge 线动机文档，**2026-09-27 随该线移出 mymain**） — archived-moved（冻结墓碑）

## history/

- [history/timeline.md](history/timeline.md) — 分支编年史（发布/rebase/大事件，倒序） — active
