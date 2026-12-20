# opencode-serve 镜像使用说明书

> - **版本**: 见 §12.1「当前交付」；§5/§7/§11 命令示例中的旧 tag 为示例值，按当前交付替换
> - **架构**: AMD64 (Linux)
> - **基础镜像**: Ubuntu 22.04 + Python 3.12 + Node.js 20

---

## 目录

1. [概述](#1-概述)
2. [架构](#2-架构)
3. [前置条件](#3-前置条件)
4. [快速开始](#4-快速开始)
5. [构建镜像](#5-构建镜像)
6. [配置](#6-配置)
7. [部署](#7-部署)
    - 7.4 [持久化存储（挂盘）](#74-持久化存储挂盘)
8. [记忆生命周期](#8-记忆生命周期)
9. [服务验证](#9-服务验证)
10. [周期任务](#10-周期任务)
11. [ECS 部署](#11-ecs-部署)
12. [镜像仓库](#12-镜像仓库)
13. [故障排查](#13-故障排查)
14. [维护与升级](#14-维护与升级)

---

## 1. 概述

`opencode-serve` 是一个面向 A 股量化研究的 OpenCode Web Server 容器镜像。它打包了完整的 AI 代理研究环境：

- **OpenCode** Web Server（HTTP API + WebSocket），端口 4096
- **OMO**（oh-my-openagent）并行任务分解插件
- **Vibe-Trading**（mymain 分支，2026-09-26 对齐 v0.1.15 上游基线）— 量化研究引擎；MCP 工具数以运行期 `tools/list` / entrypoint 统计为准，随 `VT_MEMORY_MCP_TOOLS` 变化（置 `1` 时额外 5 个 `memory_*` 工具），口径见 §6.3
- **data-warehouse** Skill — ClickHouse 数据仓库查询接口
- **html-report** Skill — 手工离线 HTML 导出（非产品报告路径；产品回测报告由控制面渲染）
- **MemoryGuard** Middleware — 自动记忆管理（Hook 触发，零 LLM 依赖）

### 核心特性

| 特性 | 说明 |
|------|------|
| 记忆自动管理 | FastMCP Middleware 拦截所有工具调用，自动 `memory_save` + `memory_reflect` |
| 记忆持久化 | `/workspace/.vt-memory/`，docker-compose volume 挂载，容器重启不丢失 |
| 分层镜像 | base（4.19GB，极少重建）→ app（每次部署重建） |
| ClickHouse 集成 | 199 列 T-1 A 股历史全量数据 |
| ClickHouse 语义层 | `ch_list_tables` / `ch_describe_table` / `ch_query`（llm_role 只读守卫，详见 6.3） |
| 实时数据补数 | 当日 OHLCV 通过 tencent/akshare/yfinance 实时获取 |
| 周期任务 | cron 定时执行策略，钉钉通知 |

---

## 2. 架构

```
┌─────────────────────────────────────────────────────┐
│                  opencode-serve (4096)               │
│                                                      │
│  ┌──────────┐  ┌──────────┐  ┌──────────────────┐  │
│  │ OpenCode  │  │   OMO    │  │ Vibe-Trading MCP │  │
│  │  Server   │  │  Plugin  │  │  (78/83 tools)   │  │
│  │           │  │          │  │  ┌─────────────┐ │  │
│  │           │  │          │  │  │MemoryGuard  │ │  │
│  │           │  │          │  │  │Middleware   │ │  │
│  │           │  │          │  │  └──────┬──────┘ │  │
│  └──────────┘  └──────────┘  └─────────┼────────┘  │
│                                         │            │
│  ┌──────────────────┐   ┌───────────────▼──────────┐ │
│  │  Skills (13)      │   │  /workspace/.vt-memory/  │ │
│  │  ~/.config/opencode│  │  - reflections/          │ │
│  │   /skills (global)│   │  - persistent store      │ │
│  │  （挂载不受影响）  │   │  - quality scoring       │ │
│  └──────────────────┘   └──────────────────────────┘ │
└─────────────────────────────────────────────────────┘
         │                    │
         ▼                    ▼
   ┌──────────┐       ┌──────────────┐
   │ClickHouse│       │  DashScope    │
   │(T-1 数据) │       │ (deepseek-v4.1-flash-1017) │
   └──────────┘       └──────────────┘
```

### 镜像分层策略

```
┌────────────────────────────────────────────────────────┐
│ opencode-serve:v3.22.0-upstream-align-20261201         │
│ ├── OMO plugin 预烘焙缓存 (~/.cache/opencode/packages, │
│ │   oh-my-openagent@5.1.88, ~241MB) + models.json      │
│ ├── Vibe-Trading mymain (editable install)             │
│ ├── 项目文件 (configs, skills, scripts)                │
│ └── entrypoint.sh (渲染配置 + 后台预热)                │
├────────────────────────────────────────────────────────┤
│ opencode-serve-base:latest  (3.02GB)                   │
│ ├── Ubuntu 22.04                                       │
│ ├── Python 3.12 (deadsnakes PPA)                       │
│ ├── Node.js 20                                         │
│ ├── OpenCode CLI (pin 1.19.6)                          │
│ ├── playwright + chromium                              │
│ └── pip 预装包 (plotly, ta, loguru, etc.)              │
└────────────────────────────────────────────────────────┘
```

> **v3.2.0 零下载启动**：插件与模型目录已在构建期预烘焙，容器启动与首次请求**不访问 npm / models.dev / posthog**（离线 E2E 验证通过）。app 层不再重复安装 opencode-ai（旧版 ~594MB 冗余层已移除）。

---

## 3. 前置条件

### 必需

| 项目 | 说明 |
|------|------|
| Docker 20.10+ | 支持 `--platform linux/amd64` |
| DashScope API Key | 阿里云百炼，LLM 推理 |
| ClickHouse 实例 | A 股数据仓库 |

### 可选

| 项目 | 说明 |
|------|------|
| 钉钉机器人 Webhook | 周期任务通知 |
| 阿里云容器镜像服务 | 镜像推送/拉取 |
| Tushare Token | 数据同步 |
| OSS Bucket | 跨机 VT 源码传输 |

---

## 4. 快速开始

```bash
# 1. 克隆仓库
git clone https://github.com/shadowinlife/vibetrading-opencode-instruct.git
cd vibetrading-opencode-instruct

# 2. 配置环境变量
cp .env.example .env
# 编辑 .env 填入实际值

# 3. 拉取基础镜像（跳过本地构建 base）
docker pull registry.cn-hangzhou.aliyuncs.com/<your-registry-namespace>/opencode-serve-base:latest
docker tag registry.cn-hangzhou.aliyuncs.com/<your-registry-namespace>/opencode-serve-base:latest opencode-serve-base:latest

# 4. 构建 app 镜像
# 方式 A: 从本地 VT 源码
VT_SOURCE=../Vibe-Trading ./build.sh --app --tag v3.2.0-mymain

# 方式 B: 从 GitHub clone
VT_SOURCE=https://github.com/shadowinlife/Vibe-Trading.git ./build.sh --app --tag v3.2.0-mymain

# 5. 启动
docker compose up -d

# 6. 访问
curl http://localhost:4096/health
```

---

## 5. 构建镜像

### 5.1 build.sh 脚本

```bash
./build.sh [--base|--app] [--tag TAG] [--push] [--dry-run]
```

| 参数 | 说明 |
|------|------|
| `--base` | 构建基础镜像（极少使用） |
| `--app` | 构建 app 镜像（默认） |
| `--tag TAG` | 镜像标签，默认 `latest` |
| `--push` | 构建后推送。目标 = `$IMAGE_REGISTRY`（完整仓库路径；解析顺序：环境变量 → `OpencodeAgent/.env` 定向提取），base 镜像默认 `${IMAGE_REGISTRY}-base`（`BASE_IMAGE_REGISTRY` 可覆盖）。**无 hardcode 兜底 registry**：目标未解析时 fail-fast 退出，杜绝静默误推到废弃仓库 |
| `--dry-run` | 仅打印命令，不执行 |

### 5.2 构建基础镜像

```bash
# 仅当基础依赖变更时执行（新增系统包/Python 包/Node 包）
./build.sh --base --tag latest
```

基础镜像包含 Ubuntu 22.04 + Python 3.12 + Node.js 20 + OpenCode CLI + playwright + 预装 pip 包（plotly, ta, loguru 等）。构建时间约 15-20 分钟。

### 5.3 构建 app 镜像

```bash
# VT_SOURCE 环境变量指定 Vibe-Trading 源码位置
VT_SOURCE=../Vibe-Trading ./build.sh --app --tag v3.2.0-mymain        # 本地目录
VT_SOURCE=https://github.com/shadowinlife/Vibe-Trading.git ./build.sh # GitHub URL
VT_SOURCE=vendor/Vibe-Trading ./build.sh --app --tag v3.2.0-mymain    # 预解压目录
```

app 镜像构建时间约 5-8 分钟（基础镜像已缓存）。

**ECharts vendor 完整性门（VT-STRAT-0018 R2）**：build.sh 在 docker build 前运行
`scripts/check_vendor_integrity.py --skills-root skills`，对账
`generate-interactive-business-report/vendor/manifest.json` 的 sha256/bytes 与**两份**
bundle 副本（engine vendor + html-report 资产）；不符 fail-fast。Dockerfile 在
`COPY skills/` 后 RUN 同一脚本（权威镜像门），entrypoint 启动时带 `--repair` 再查
（好副本自愈坏副本，双坏拒启）。升级 ECharts bundle 必须同时更新两份副本 + manifest
sha256/bytes；`.gitattributes` 已把两份 bundle 标 `-text`，任何 checkout 不做 EOL 归一化。
启动期若触发 `VENDOR REPAIR FIRED`，`check_startup_readiness.sh` 判发布失败（镜像不得带病出厂）。

### 5.4 跨平台构建

```bash
# 在 ARM64 (Apple Silicon) 上构建 AMD64 镜像
DOCKER_PLATFORM=linux/amd64 VT_SOURCE=../Vibe-Trading ./build.sh --app --tag v3.2.0-mymain
```

---

## 6. 配置

### 6.1 环境变量 (.env)

| 变量 | 必需 | 默认值 | 说明 |
|------|------|--------|------|
| `DASHSCOPE_API_KEY` | ✅（仅直连模式） | — | DashScope API Key。代理模式下不需要（真实 key 不进沙箱，由 RM 上游注入；生产池自 2026-10-09 起已移除该变量）。v3.20.1 起 entrypoint 自动桥接 `LLM_API_KEY`→`DASHSCOPE_API_KEY`，显式设置优先 |
| `LLM_BASE_URL` | ❌ | 空 | v3.4.0-mymain 起（Phase 9a）：RM 内嵌 LLM 代理地址。非空时 `render_config.py` 渲染 `provider.alibaba-cn.options.{baseURL,apiKey,headers.x-sandbox-id=HOSTNAME}` 指向代理；空 = 直连模式（仅渲染 `provider.models`，不渲染 `provider.options`） |
| `LLM_API_KEY` | ❌ | 空 | 沙箱→RM 代理的调用凭证（渲染 gate 仅看 `LLM_BASE_URL` 非空；生产恒两者同设——缺本键时 apiKey 渲染为空串，请求将被代理 401 拒绝）。v3.20.1 起 entrypoint 同时桥接 `LLM_BASE_URL`→`DASHSCOPE_BASE_URL`（仅在 key 被桥接时），VT swarm/LangChain 与 opencode 走同一代理端点 |
| `OPENCODE_SERVER_PASSWORD` | ✅ | — | Web Server 密码 |
| `CLICKHOUSE_HOST` | ✅ | — | ClickHouse 地址 |
| `CLICKHOUSE_PORT` | ❌ | `8123` | ClickHouse HTTP 端口 |
| `CLICKHOUSE_DATABASE` | ❌ | `ashare` | 数据库名 |
| `CLICKHOUSE_USER` | ❌ | `default` | 用户名 |
| `CLICKHOUSE_PASSWORD` | ❌ | — | 密码 |
| `CLICKHOUSE_LLM_USER` | ❌ | — | ClickHouse `llm_role` 只读用户名，供 VT `ch_*` 语义层工具使用（见 6.3） |
| `CLICKHOUSE_LLM_PASSWORD` | ❌ | — | `llm_role` 只读用户密码；不配置时 `ch_list_tables`/`ch_describe_table`/`ch_query` 不可用，其余 VT 工具不受影响 |
| `DINGTALK_WEBHOOK` | ❌ | — | 钉钉机器人 Webhook |
| `SMTP_HOST` | ❌ | — | SMTP 服务器 |
| `SMTP_AUTH_CODE` | ❌ | — | SMTP 授权码 |
| `LANGCHAIN_PROVIDER` | ❌ | `dashscope` | LLM 提供商 |
| `LANGCHAIN_MODEL_NAME` | ❌ | `qwen3.8-max` | VT LangChain 内部模型名；OMO 走 opencode provider，不受此变量影响 |
| `LANGCHAIN_TEMPERATURE` | ❌ | `0.3` | 生成温度 |
| `TUSHARE_TOKEN` | ❌ | — | Tushare Pro Token |

### 6.2 记忆配置

| 变量 | 默认值 | 说明 |
|------|--------|------|
| `VT_MEMORY` | `full` | 记忆模式：`full` 启用全部 |
| `VT_MEMORY_MCP_TOOLS` | `1` | 启用 MCP 记忆工具 |
| `VT_MEMORY_BASE_DIR` | `/workspace/.vt-memory` | 记忆存储路径 |

这些变量在 Dockerfile 中预设，通常无需手动修改。

**启动行为变量（v3.2.0+ 镜像 ENV 预设，零下载启动）**：

| 变量 | 镜像默认 | 说明 |
|------|--------|------|
| `OMO_VERSION` | `5.1.88` | 预烘焙插件版本（构建 ARG 提升为 ENV）；升级需 Dockerfile ARG / opencode.json.tmpl / tui.json / entrypoint fallback **四处逐字一致**后重建。本轮 5.1.35→5.1.88（npm latest）；历史 5.1.40 首启 `/config` 挂起经复核为 project-scope 插件安装问题（非 5.1.40 本身缺陷），双 scope 预烘下离线首启通过 |
| `OMO_DISABLE_POSTHOG` | `1` | 禁用 OMO PostHog 遥测（含每日 daily-active 打点） |
| `OMO_SEND_ANONYMOUS_TELEMETRY` | `0` | 禁用 OMO 匿名遥测 |
| `OPENCODE_DISABLE_MODELS_FETCH` | `1` | 禁用 models 目录后台刷新（目录已构建期固化于 `~/.cache/opencode/models.json`）；在线环境想恢复刷新，运行时覆盖为空值即可 |
| `OPENCODE_DISABLE_AUTOUPDATE` | `1` | 禁用 opencode 自更新检查 |
| `SKIP_VT_VERIFY` | `0` | 置 `1` 跳过 entrypoint 的 VT MCP 运行时校验（构建期已门禁，可省 ~1.5-3s 启动时间） |
| `VT_STARTUP_BUDGET_S` | `300` | 启动墙钟总预算：覆盖 20s settle + 首次 `/config` 预热 + VT MCP 连接闸门；用尽即退出容器。与 `RM_ROUTE_WAIT_BUDGET_S` / startupProbe 预算同向，改一处必须一起重算 |

> **启动时序（v3.2.0+）**：entrypoint 渲染配置 → 校验插件缓存存在 → （可选）VT verify → 启动 `opencode serve` → **后台预热请求**触发首次 bootstrap（纯本地初始化，无任何下载）→ **校验 opencode 侧 VT MCP 已连接**（`GET /mcp?directory=/workspace` 中 `vibe-trading` 必须为 `connected`，否则容器退出；更早用尽的 `VT_STARTUP_BUDGET_S` 同样判失败）。注意：opencode 在 bootstrap 完成前会挂起入站 HTTP 请求（固有行为），生产侧应以 healthcheck 状态为准再接流量；预热完成后首次业务请求实测 <1s。

> **配置落盘与键名（v3.13+）**：渲染结果同时写到 `$HOME/.opencode/opencode.json` 与 `/workspace/.opencode/opencode.json`，避免 Pod 的 `HOME` 与镜像用户不一致时 opencode 找不到配置。local MCP 的环境变量键是 **`environment`**——opencode 的 `mcp.<name>` schema 为 `additionalProperties: false`，写成 `env` 会被**静默丢弃**（MCP 仍显示 connected，但子进程拿不到 `CLICKHOUSE_*`，`ch_*` 语义层全部失效）。`render_config.py` 现在对该块做渲染期校验，模板回退源固定在 `/opt/opencode-config/`。

### 6.3 VT MCP 工具特性（v0.1.16 基线 + FE-1 增强）

本镜像的 Vibe-Trading 基线为 **mymain @ 上游 `596fcf3d` 对齐（2026-10-17，上游历史重写后自 b1f6ce71 等价点前进 296 commit，v0.1.16 后开发段；新增 get_fund_nav / Gildata 研究三件套 / adapt_strategy 等上游工具）**。**MCP 工具数不在此写死**：唯一口径是运行期 `tools/list` 的返回条数与 entrypoint 日志 `VT MCP server OK — N tools registered`，数量随 Vibe-Trading 基线版本与 `VT_MEMORY_MCP_TOOLS` 变化（置 `1`——本镜像默认开启——时额外注册 5 个 `memory_*` 工具）。配套资产：**91 个内置 skills**、**30 个 swarm 多智能体预设**。

相对 v3.2.0-mymain（v0.1.13 基线），新增以下能力：

| 能力 | 说明 |
|------|------|
| backtest 结构化 summary（FE-1 R1/R4） | `backtest` 成功信封新增 `summary` 字段：run_id / title / codes / 日期区间 / interval / initial_cash / **完整 metrics 对象**（非 stdout 字符串）/ ≤50 点等步长 `equity_preview`（首末点必含）/ `artifact_paths`（含按标的的 ohlcv 路径）/ warnings；顶层 `artifacts` 同步新增 `ohlcv` 键。旧字段逐字节不变，前端无需再二次解析 stdout，且不受 stdout 2000 字符截断影响 |
| `read_run_artifact` 工具（FE-1 R2） | 大 CSV 产物的分块结构化读取：`rows`（offset 分页，跟随 `next_offset` 无损遍历）/ `downsample`（等步长降采样、首末 pin，一次调用喂图）/ `meta`（形状探测）；白名单枚举（equity/trades/metrics/positions/target_positions/ohlcv:&lt;CODE&gt;/run_card/progress）+ 防路径穿越 + ~120K 字符字节预算（整记录收缩，绝不产出破碎 JSON） |
| 回测进度信号（FE-1 R5'） | 引擎子进程按阶段写 `<run_dir>/progress.json`（validate→signal→data_load→simulate→matching→metrics→artifacts→done/failed；原子写、best-effort、绝不改变回测行为），经 `read_run_artifact(artifact="progress")` 轮询。MCP 层 backtest 每 20s 发 progress 心跳——opencode 丢弃其内容但据此重置调用超时（见 6.5） |
| `get_market_data` 契约自描述（FE-1 R3） | 成功信封顶层新增 `schema_version: "1.0"`；`_provenance` 每 symbol 新增 `date_field`（该标的 bar 实际使用的日期键名，如 `trade_date`）。加法-only，不改任何既有键名；错误信封逐字节透传 |
| 上游 v0.1.16 对齐（88 commits） | run_card schema **1.0**（hash-only tool traces + verified evidence）、回测超时保留日志（超时信封含 stdout/stderr）、`read_file` 报告可读范围与目录列举、免费行情源失败处理加固（全 symbol 未解析 → `status:error` 信封）、`.US` 后缀仅问美股、grounding 修正批次、loader health canary |

#### `ch_*` 语义层安全模型

`ch_query` 是受多重守卫的"灵活性通道"，安全约束在 VT 侧强制执行：

- **凭据隔离**：只使用专用 `llm_role` 只读账号（`CLICKHOUSE_LLM_USER` / `CLICKHOUSE_LLM_PASSWORD`）连接，绝不使用 `default` 用户
- **SQL AST 守卫**：SQL 必须经 sqlglot 解析为**单条普通 SELECT**；任何 DDL/DML（INSERT/UPDATE/DELETE/DROP/ALTER/CREATE/TRUNCATE）、SYSTEM/SET/USE/KILL 类语句、GLOBAL IN/JOIN、SETTINGS 子句、INTO 目标、ashare 白名单之外的表一律拒绝
- **结果限额**：最外层 SELECT 强制注入/钳制 `LIMIT 500`，结果体积上限约 50KB（超出显式截断并提示），服务端查询超时 30 秒
- **审计日志**：每次调用追加一条 JSON 记录到 `~/.vibe-trading/logs/ch_query_audit.jsonl`

> ⚠️ `CLICKHOUSE_LLM_USER` / `CLICKHOUSE_LLM_PASSWORD` 未配置时，这 3 个 `ch_*` 工具返回 `missing_llm_role_credentials` 错误而不可用，但**其余所有 VT 工具正常工作**（数据仓库查询仍可通过 `data-warehouse` Skill 走 `CLICKHOUSE_USER`）。

### 6.4 VT 工具禁用策略（vibe-trading-tools.json）

`config/vibe-trading-tools.json` 是**工具治理清单**：容器启动时由 `config/render_config.py` 将其 `disabled` 列表编译为 opencode `permission` deny 项（键格式 `vibe-trading_<工具名或 glob>`），**被 deny 的工具不进入模型可见工具列表**——既降低每轮工具 schema 的上下文税，也收窄攻击面。清单本身是声明式单一事实源，改清单 + 重启容器即生效。

当前策略：`trading_*` —— 禁用全部 8 个只读交易连接器工具（`trading_account` / `trading_check` / `trading_connections` / `trading_history` / `trading_orders` / `trading_positions` / `trading_quote` / `trading_select_connection`）。本容器为纯研究部署、不配置任何 broker connector，这些工具只产生 schema 成本而无能力收益。

恢复方式：从 `disabled` 移除对应条目后重启容器。

> 历史说明：历史版本曾列出 `trading_place_order` / `trading_cancel_order` / `trading_modify_order` / `trading_place_bracket` 四个禁用项——但 mymain 的 MCP 面**从未暴露**任何下单/撤单工具（它们仅存在于 agent + CLI 侧），这些条目属于对不存在工具的无效禁用，已在 v2.1.0-mymain 移除。另：v2.1.0 期间清单曾被 COPY 进镜像但无消费者（opencode 不读该文件名），2026-08-21 起经 `render_config.py` 真正生效。

### 6.5 工具载荷与超时上限（FE-1 R7 契约文档）

前端 / Agent 消费 VT MCP 工具结果时存在三层独立的载荷上限（opencode 版本对应：本镜像 pin `opencode-ai@1.19.6`；下表 Truncate/超时行为经 1.18.18 源码核实，1.19.0 经 v3.6.0 冒烟 Stage2 实证启动接受同一配置键，1.19.6 沿用同一配置键，跨版本语义未逐行复核）：

| 层 | 上限 | 超限行为 | 配置位置 |
|---|---|---|---|
| ① VT `read_file` 工具 | **50,000 字符** | 前缀截断，尾部追加 `... (truncated)` 标记（不报错、不写盘） | 代码常量 `agent/src/tools/read_file_tool.py` `_OUTPUT_LIMIT` |
| ② opencode Truncate（**所有** MCP 工具结果统一过此层） | opencode 默认 2,000 行 / 50KB；**本镜像提升为 8,000 行 / 256KB** | 全文写盘到 opencode truncation 目录，模型与前端 SSE 只收到前缀预览 + `metadata.truncated/outputPath`——**JSON 会被拦腰截断**，因此 VT 侧大载荷工具自带更低的③层预算 | `opencode.json` 顶层 `tool_output.{max_lines,max_bytes}`（本镜像 tmpl 已配置并有单测 pin） |
| ③ VT `read_run_artifact` 工具 | **~120,000 字符/页**（`_BYTE_BUDGET`） | 整记录收缩：`rows` 模式缩小 `returned_rows` 并给出诚实的 `truncated`/`next_offset`；`downsample` 模式减少采样点并重算 `stride`——**永不产出破碎 JSON**，尾部永不静默丢失 | 代码常量 `agent/src/tools/run_artifact_tool.py` |

MCP 调用超时（与载荷正交，经 1.18.18 源码核实；1.19.0 启动接受性经冒烟实证，1.19.6 沿用）：

| 项 | 值 | 说明 |
|---|---|---|
| opencode MCP callTool 默认超时 | **60s**（TS SDK `DEFAULT_REQUEST_TIMEOUT_MSEC=60_000`） | 未配置时分钟级回测必然超时——这是 v3.2.0 及以前镜像的潜在缺陷 |
| **本镜像 per-server 配置** | `timeout: 600000`（10 分钟） | `opencode.json` → `mcp.vibe-trading.timeout`（连接超时同用此值；有单测 pin） |
| 心跳重置 | backtest 工具每 **20s** 发一条 MCP progress notification | opencode `resetTimeoutOnProgress: true`——每条通知重置超时窗口（双保险）。⚠️ 通知**内容**被 opencode 空回调丢弃，不会到达前端 SSE；前端进度请经 `read_run_artifact(artifact="progress")` 轮询 `progress.json` |
| VT 引擎内部超时 | 默认 **300s**（`Runner` timeout，环境变量可配） | 内部超时先于 MCP 超时到达：工具返回含 stdout/stderr 的超时错误信封（上游 18988fbe），而非 MCP 层断连 |

---

## 7. 部署

### 7.1 docker-compose（推荐）

```yaml
# docker-compose.yml
services:
  opencode-web:
    image: opencode-serve:v3.2.0-mymain
    container_name: opencode-web
    restart: unless-stopped
    ports:
      - "4096:4096"
    env_file:
      - .env
    volumes:
      - ./volumes/cron-state:/workspace/cron_jobs/state
      - ./volumes/cron-logs:/workspace/cron_jobs/logs
      - ./volumes/vt-memory:/workspace/.vt-memory
    deploy:
      resources:
        limits:
          memory: 6G
          cpus: '0.8'
    logging:
      driver: json-file
      options:
        max-size: "50m"
        max-file: "3"
```

> **挂载约定（v3.16+）**：允许只挂 `/workspace` 的子目录；**整体**挂载 `/workspace` 只在挂载内容同时提供 `entrypoint.sh` 与工作区内容（`AGENTS.md`、`scripts/`、`cron_jobs/`）时才可用——镜像 `ENTRYPOINT ["/workspace/entrypoint.sh"]`，缺该文件容器直接以 127 退出。skills 烘焙在全局配置目录 `/home/opencode/.config/opencode/skills/`，**不在 `/workspace` 内**，因此任何挂载都不会影响 skill 能力。`AGENTS.md`、`scripts/`、`cron_jobs/` 属于工作区内容：整体挂载 `/workspace` 时挂载方必须自带，缺失属部署配置错误——容器只打印 `skills root=... loaded=N` 诊断行，不回填、不阻断。

```bash
# 启动
docker compose up -d

# 查看日志
docker compose logs -f

# 停止
docker compose down
```

### 7.2 docker run

```bash
docker run -d \
  --name opencode-web \
  -p 4096:4096 \
  --env-file .env \
  -v ./volumes/cron-state:/workspace/cron_jobs/state \
  -v ./volumes/cron-logs:/workspace/cron_jobs/logs \
  -v ./volumes/vt-memory:/workspace/.vt-memory \
  --memory 6g \
  --cpus 0.8 \
  --restart unless-stopped \
  opencode-serve:v3.2.0-mymain
```

### 7.3 从 Registry 部署

```bash
# 拉取镜像
docker pull registry.cn-hangzhou.aliyuncs.com/<your-registry-namespace>/opencode-serve:v3.2.0-mymain

# 标记本地
docker tag registry.cn-hangzhou.aliyuncs.com/<your-registry-namespace>/opencode-serve:v3.2.0-mymain opencode-serve:v3.2.0-mymain

# 启动
docker compose up -d
```

### 7.4 持久化存储（挂盘）⚠️ 关键

容器本身是无状态的——删除容器即丢失所有内部数据。以下三类数据**必须**通过 volume 挂载到宿主机持久化：

| 容器内路径 | 宿主机路径 | 数据内容 | 丢失后果 |
|-----------|-----------|---------|---------|
| `/workspace/.vt-memory/` | `./volumes/vt-memory` | 记忆库（persistent、reflections、archive） | 所有跨会话经验、策略反思、回测教训全部丢失 |
| `/workspace/cron_jobs/state/` | `./volumes/cron-state` | 周期任务状态（registry.json、任务锁） | 任务注册信息丢失，需重新注册 |
| `/workspace/cron_jobs/logs/` | `./volumes/cron-logs` | 周期任务执行日志 | 历史执行记录丢失，无法审计 |

#### 挂盘检查清单

```bash
# 1. 确认宿主机目录存在
ls -la volumes/vt-memory volumes/cron-state volumes/cron-logs

# 2. 启动后确认容器内挂载生效
docker exec opencode-web df -h | grep workspace
# 预期输出：宿主机磁盘而非 overlay

# 3. 确认记忆目录可写
docker exec opencode-web touch /workspace/.vt-memory/.write-test && \
  docker exec opencode-web rm /workspace/.vt-memory/.write-test && \
  echo "OK: vt-memory writable"

# 4. 确认宿主机能看到写入数据
docker exec opencode-web ls /workspace/.vt-memory/
ls volumes/vt-memory/
# 两边内容应一致
```

#### 未挂盘的后果

如果**不挂载**以上 volume：

- **记忆数据**：容器重启后丢失所有历史记忆，AI 每次都是"零经验"开始
- **周期任务**：`registry.json` 丢失，所有定时策略停止执行
- **执行日志**：无法回溯历史执行记录，问题排查困难

#### 可选挂载（按需）

| 容器内路径 | 用途 | 建议场景 |
|-----------|------|---------|
| `/workspace/analysis/` | 分析报告（Markdown/JSON） | 需要持久化保存分析结果 |
| `/home/opencode/.vibe-trading/reports/` | 手工 HTML 导出归档 | 仅离线导出；无 nginx |
| `/home/opencode/.vibe-trading/runs/` | 回测运行目录（config + artifacts） | 需要保留回测记录 |
| `/workspace/tmp/` | 临时文件 | 调试排查 |

挂载方式（在 `docker-compose.yml` 或 `docker run -v` 中添加）：

```yaml
volumes:
  - ./volumes/vt-memory:/workspace/.vt-memory
  - ./volumes/cron-state:/workspace/cron_jobs/state
  - ./volumes/cron-logs:/workspace/cron_jobs/logs
  # 可选
  - ./volumes/analysis:/workspace/analysis
  - ./volumes/runs:/home/opencode/.vibe-trading/runs
  - ./volumes/reports:/home/opencode/.vibe-trading/reports
```

---

## 8. 记忆生命周期

### 8.1 自动触发机制（MemoryGuard Middleware）

MemoryGuard 是 mymain 分支的核心特性，在 FastMCP 层面拦截所有 Vibe-Trading 工具调用，自动执行记忆管理，**完全不依赖 LLM 提示词**。

| 阶段 | 触发条件 | 动作 |
|------|---------|------|
| 每次工具调用 | 全部 VT MCP 工具（数量以 `tools/list` 为准；`VT_MEMORY_MCP_TOOLS=1` 时含 5 个 `memory_*`） | `memory_save`（工具名、参数、结果、耗时） |
| 回测/因子分析/交易日志后 | `backtest`、`factor_analysis` 等 | `memory_reflect`（sharpe、max_drawdown 等指标） |
| 容器启动时 | entrypoint 阶段 | `memory_status` 验证 |

### 8.2 记忆存储

```
/workspace/.vt-memory/
├── persistent/          # 持久化记忆（JSON）
├── reflections/         # 反思课程（JSONL append-only）
├── archive/             # 归档区（低质量记忆）
└── index.json           # 记忆索引
```

### 8.3 记忆管理特性

- **质量评分**：基于来源可靠性、验证次数、时间衰减
- **艾宾浩斯遗忘曲线**：长时间未使用自动降权
- **归档 GC**：低质量记忆移入归档区，不注入主上下文
- **跨会话持久化**：volume 挂载保证容器重启不丢失

### 8.4 验证记忆是否正常工作

```bash
# 进入容器
docker exec -it opencode-web bash

# 检查记忆目录
ls -la /workspace/.vt-memory/

# 检查 entrypoint 日志
docker logs opencode-web 2>&1 | grep "VT_MEMORY"

# 预期输出：
# [entrypoint] VT_MEMORY=full, VT_MEMORY_MCP_TOOLS=1 → memory tools enabled
# [entrypoint] VT_MEMORY_BASE_DIR=/workspace/.vt-memory
```

---

## 9. 服务验证

### 9.1 启动日志检查

```bash
docker logs opencode-web 2>&1 | grep "\[entrypoint\]"
```

预期输出（v3.24.0 起 entry 与 bootstrap 并行启动，entry 标记早于 warmup/MCP）：
```
[entrypoint] Fixed venv python symlinks → /usr/bin/python3
[entrypoint] opencode.json rendered from template → /home/opencode/.opencode/opencode.json
[entrypoint] opencode.json project-scope copy → /workspace/.opencode/opencode.json
[entrypoint] ClickHouse OK — warming schema cache
[entrypoint] VT MCP server OK — <N> tools registered
[entrypoint] VT_MEMORY=full, VT_MEMORY_MCP_TOOLS=1 → memory tools enabled
[entrypoint] starting strategy-run entry on 0.0.0.0:8000
strategy-run entry listening on 0.0.0.0:8000
[entrypoint] warmup complete — first client request will be fast
[entrypoint] VT MCP connected — vibe-trading tools are in the model tool surface
[entrypoint] strategy-run entry /health OK → http://127.0.0.1:8000/health (<S>s after entrypoint start)
[entrypoint] supervising opencode (pid=<P>) and strategy-run entry (pid=<Q>)
```

> **启动时序（VT-IMG-0003，v3.24.0 起）**：strategy-run entry 在 `opencode serve` 之后、
> `sleep 20` settle / `/config` warmup / VT MCP 门禁**之前**并行启动，因此 entry `/health`
> 不再以 `VT MCP connected` 为前置（旧串行形态下 entry 要等 MCP 收敛后才启动，是 >300s
> 暖机尾延迟的结构根因）。四标记语义不变：listening / warmup complete / VT MCP connected /
> strategy-run entry listening 仍须齐全；MCP 门禁仍 FATAL（金融工具面未连接即拒绝服务），
> 且现在并行 entry 若在门禁期间死亡也会快速失败。entry 与 opencode 端口不同（8000 vs 4096），
> 并行启动无 bind 歧义。

> 工具数由 entrypoint 在运行期统计（日志 `VT MCP server OK — N tools registered`），并可用 `tools/list` 复核；数量随 Vibe-Trading 基线版本与 `VT_MEMORY_MCP_TOOLS` 变化（置 `1`——本镜像默认——时额外 5 个 `memory_*` 工具），本文档不写死数字。口径见 §6.3。

### 9.2 健康检查

```bash
curl http://localhost:4096/health
# 预期: 200 OK

curl -u "opencode:${OPENCODE_SERVER_PASSWORD}" http://localhost:4096/api/v1/status
# 预期: JSON 状态信息
```

### 9.3 ClickHouse 连通性

```bash
docker exec opencode-web python3 -c "
from clickhouse_driver import Client
c = Client(host='${CLICKHOUSE_HOST}', port=${CLICKHOUSE_PORT:-8123}, user='${CLICKHOUSE_USER:-default}', password='${CLICKHOUSE_PASSWORD}')
print(c.execute('SELECT 1'))
"
```

### 9.4 VT MCP Server 验证

```bash
docker exec opencode-web /opt/venv/bin/python3 -c "
import sys; sys.path.insert(0, '/opt/vibe-trading/agent')
from mcp_server import mcp
print(f'Tools: {len(mcp._tool_manager._tools)}')
print(f'MemoryGuard: OK' if hasattr(mcp, '_middleware') else 'MemoryGuard: MISSING')
"
```

### 9.5 启动就绪检查（镜像打包期门禁）

`opencode serve` 会先绑定 `:4096`、再完成首次 `/config` bootstrap。该 bootstrap 若很慢，
缺少 startupProbe 的 Pod 会过早 Ready，请求直接撞上 ReadTimeout。下面的脚本在**镜像**
上量出「容器启动 → 首次认证 `GET /config` 返回 200」与「容器启动 → VT MCP 连接」的墙钟，
把慢镜像和「能聊天但没有金融工具」的镜像都挡在打包阶段。自 VT-STRAT-0018 起还复核
镜像内 ECharts vendor 双副本对账 manifest（不带 --repair），并把启动期
`VENDOR REPAIR FIRED` 标记判为失败——靠启动自愈掩盖的坏镜像不得放行。

```bash
cd OpencodeAgent
./scripts/check_startup_readiness.sh                    # 默认镜像与 60s 预算
IMAGE=opencode-serve:v3.17.0-upstream-align-20261102 \
  STARTUP_BUDGET_S=300 REQUIRE_IMAGE=1 ./scripts/check_startup_readiness.sh
```

> 2026-12-14 v3.24.1-research-html-delivery-20261214（opencode 1.19.6 + OMO 5.1.88）QEMU 离线实测
> （`OFFLINE=1`、`STARTUP_BUDGET_S=300`、`REQUIRE_IMAGE=1`；交付镜像 image ID `e2dc1eb4a2a0`）：
> 门禁四条标记齐全：listening **6.1s**、`strategy-run entry listening` **4.8s**、
> `warmup complete`（首次 `/config` 200）**24.7s**、VT MCP connected **27.7s**；
> 另复核 entry `/health` 200 **29.9s**。**新增 vendor 断言 PASS**：镜像内
> `check_vendor_integrity.py` 输出 `vendor integrity OK: sha256 659dafd219f4… (1121884 bytes, both copies)`，
> 无 `VENDOR REPAIR FIRED`。镜像内门三态实证：intact rc=0 → 压平 55B 路径文本 rc=1（fail-fast）
> → `--repair` rc=0 + VENDOR REPAIR FIRED → 复核 rc=0；最小 chart fixture 箱内渲染
> **1,174,772 B**（内联 runtime ≥1MB）+ 自包含/运行时存在门 PASS（VT-STRAT-0018 R2/R3）。
> QEMU 数字只用于同环境前后对比，不代表 native amd64 生产时延。
>
> 2026-12-14 v3.24.0-entry-warmup-governance-20261214（opencode 1.19.6 + OMO 5.1.88）QEMU 离线实测
> （`OFFLINE=1`、`STARTUP_BUDGET_S=300`、`REQUIRE_IMAGE=1`；交付镜像 image ID `5915338b073a`，
> 双仓同 digest `sha256:114ec08dd9dd…`）：
> 门禁四条标记齐全：listening **7.1s**、`strategy-run entry listening` **5.6s**、
> `warmup complete`（首次 `/config` 200）**25.5s**、VT MCP connected **28.9s**；
> 另复核 entry `/health` 200。PASS。
> **结构性改善（VT-IMG-0003）**：entry 并行启动后 `entry listening` 从 v3.17.0 串行的 **32.6s**
> 降到 **5.6s**——entry `/health` 在 bootstrap 早期即可答，不再等 MCP 收敛（28.9s）。
> 代码复审（spec 轴）补修：entry 在 settle/warmup 期间死亡亦快速 FATAL（bootstrap 存活检查），
> 闭合并行启动引入的快速失败盲窗。
> 同镜像离线合同冒烟：`/health` 200、服务路由（`/strategy-runs/{id}`、`/backtest/prepare`）
> 无 token 返回 401（鉴权门禁，非 404）、未注册路径 404（无 catch-all）——0013/0014 合同面零回归。
> 字节码预烘：镜像内 1646 个 `.pyc`（`compileall`），VT 树对 opencode 只读 ⇒ 启动期零 `.pyc` 写盘。
> 目录拉取防御：`OPENCODE_DISABLE_MODELS_FETCH=1` + `OPENCODE_MODELS_PATH=/opt/opencode/models.json`
> （HOME 无关）+ `OPENCODE_MODELS_URL=http://127.0.0.1:1` fail-fast canary；离线启动零目录网络。
> QEMU 数字只用于同环境前后对比，不代表 native amd64 生产时延；生产预算仍按 §10.4 startupProbe 口径。
>
> 2026-11-02 v3.17.0-upstream-align-20261102（opencode 1.19.3 + OMO 5.1.35）QEMU 离线实测
> （`OFFLINE=1`、`STARTUP_BUDGET_S=300`、`REQUIRE_IMAGE=1`，命令见上）：
> 门禁四条标记齐全：listening **6.6s**、`warmup complete`（首次 `/config` 200）**24.9s**、
> VT MCP connected **29.3s**、`strategy-run entry listening` **32.6s**；
> 另复核 entry `/health` 200 **35.1s**。PASS。
> 与上一次有记录的交付 v3.13.0（`/config` 26.6s、`/health` 32.3s）相比，`/config` 快 1.7s、
> `/health` 慢 2.8s。QEMU 数字只用于同环境前后对比，不代表 native amd64 生产时延；
> 生产预算仍按 §10.4 的 startupProbe 口径。
>
> 2026-10-23 v3.8.2（opencode 1.19.3 + OMO 5.1.35）QEMU 离线实测：
> listening 6.8s，首次 `/config` 200 = 164.3s；`STARTUP_BUDGET_S=300` 通过。
> 首启 bootstrap 明显慢于 v3.8.0 的 8.0s；production startupProbe 300s 仍覆盖。
> OMO 5.1.40 在 opencode 1.19.3 上首次 `/config` 挂起，镜像回退 5.1.35。

脚本行为：

| 项 | 说明 |
|----|------|
| 启动参数 | `--platform linux/amd64`、`--network none`（`OFFLINE=0` 可放开）、随机 dummy `OPENCODE_SERVER_PASSWORD`、`DASHSCOPE_API_KEY=dummy-not-a-real-key`、`VT_STARTUP_BUDGET_S=$STARTUP_BUDGET_S`（让容器闸门与脚本预算对齐）、`CLICKHOUSE_HOST=` 为空 |
| 通过条件 | 日志出现 `opencode server listening`、`[entrypoint] warmup complete`、`[entrypoint] VT MCP connected` 与 `strategy-run entry listening`；首次 `/config` 200 与 VT MCP 连接的耗时均 ≤ `STARTUP_BUDGET_S`（默认 60s）；`docker exec curl` 复核 `/config` 返回 200、`/mcp` 中 `vibe-trading` 为 `connected` |
| 失败条件 | 任一标记缺失、首次 200 或 MCP 连接超预算、容器提前退出、`/config` 复核非 200、`/mcp` 中 `vibe-trading` 不是 `connected` |
| 清理 | `trap` 保证退出时 `docker rm -f`；`KEEP_CONTAINER=1` 可保留现场 |
| 镜像缺失 | 默认打印 `SKIP` 并退出 0（便于无镜像的 CI）；`REQUIRE_IMAGE=1` 时视为失败 |
| 其它变量 | `CONTAINER_NAME` 自定义容器名；`HARD_TIMEOUT_S` 等待标记的上限（默认预算 + 60s） |

> 计量口径：`FIRST_200_S` 取容器日志里 `[entrypoint] warmup complete` 的时间戳，因此包含
> entrypoint 固定的 20s settle 等待；它量的是「容器启动 → 就绪」的墙钟，不是单次 HTTP
> 请求的耗时。跨版本对比数字时按同一口径读。

失败处置：

1. **`warmup complete` 缺失 / 超预算**：先看日志里是否出现
   `background dependency install failed`。首次 `/config` 会在
   `/home/opencode/.config/opencode` 与 `/home/opencode/.opencode` 两处安装
   `@opencode-ai/plugin`；镜像已通过 `PREBAKE_PLUGIN_SDK=1`（默认）预烘，
   `--build-arg PREBAKE_PLUGIN_SDK=0` 构建的镜像会重新付出这段成本。
2. **容器提前退出**：`docker logs <container>` 查 entrypoint 报错（配置渲染、权限、端口）。
3. **`VT MCP connected` 缺失或 `/mcp` 里 `vibe-trading` 不是 `connected`**：说明 opencode 没加载到配置或 MCP 起不来。查渲染日志（`rendered from template` / `WARNING: Jinja2 render failed` / `writing minimal config`）、容器内 `$HOME/.opencode/opencode.json` 与 `/workspace/.opencode/opencode.json` 是否同时存在，以及 `docker exec <c> /opt/venv/bin/python /opt/vibe-trading/agent/mcp_server.py` 能否手工起 stdio。
4. **QEMU 环境**：aarch64 主机模拟 amd64 时整体启动会明显变慢（v3.8.2 实测 164.3s），
   属预期差异；请到 native amd64 builder 复跑，或仅在本地用更大的预算做冒烟验证。

---

## 10. 周期任务

### 10.1 管理命令

```bash
# 进入容器
docker exec -it opencode-web bash
source /opt/venv/bin/activate

# 列出任务
python cron_jobs/manage.py list

# 注册任务
python cron_jobs/manage.py add \
  --name "daily-screening" \
  --cron "0 20 * * 1-5" \
  --prompt "执行场景 E 选股策略，筛选全 A 股 Top 10"

# 暂停 / 恢复 / 删除
python cron_jobs/manage.py pause <task_id>
python cron_jobs/manage.py resume <task_id>
python cron_jobs/manage.py remove <task_id>

# 验证测试任务
python cron_jobs/manage.py verify-test <task_id>
```

### 10.2 关键规则

1. **每次执行必须通知**（钉钉），无论结果如何
2. 通知正文必须包含执行日期（YYYY-MM-DD）
3. 使用 `opencode run --attach <url>` 触发 agent 执行（不可用 `curl POST /session`）
4. 新任务自动安排 5 分钟测试 cron，需用 `verify-test` 验证

### 10.3 日志

```bash
# 查看 cron 执行日志
ls -la volumes/cron-logs/
docker exec opencode-web cat /workspace/cron_jobs/logs/<task_id>_<timestamp>.log
```

---

## 11. ECS 部署

### 11.1 一键构建脚本

```bash
# 在 ECS (AMD64) 上执行
cd ~ && \
wget https://raw.githubusercontent.com/shadowinlife/vibetrading-opencode-instruct/main/deploy/ecs-build.sh && \
chmod +x ecs-build.sh && \
./ecs-build.sh v3.2.0-mymain
```

### 11.2 手动构建

```bash
# 1. 克隆仓库
git clone https://github.com/shadowinlife/vibetrading-opencode-instruct.git
git clone -b mymain https://github.com/shadowinlife/Vibe-Trading.git

# 2. 基础镜像（如已推送可跳过）
cd vibetrading-opencode-instruct
docker pull registry.cn-hangzhou.aliyuncs.com/<your-registry-namespace>/opencode-serve-base:latest
docker tag registry.cn-hangzhou.aliyuncs.com/<your-registry-namespace>/opencode-serve-base:latest opencode-serve-base:latest

# 3. App 镜像
VT_SOURCE=../Vibe-Trading ./build.sh --app --tag v3.2.0-mymain

# 4. 推送
docker tag opencode-serve:v3.2.0-mymain registry.cn-hangzhou.aliyuncs.com/<your-registry-namespace>/opencode-serve:v3.2.0-mymain
docker push registry.cn-hangzhou.aliyuncs.com/<your-registry-namespace>/opencode-serve:v3.2.0-mymain
```

### 11.3 OSS 桥接（当 GitHub clone 超时时）

```bash
# 本地打包 VT 源码
cd ~/Vibe-Trading && \
tar --exclude='.git' --exclude='frontend' --exclude='node_modules' \
    --exclude='__pycache__' --exclude='*.pyc' --exclude='.venv' \
    -czf /tmp/vt-mymain.tar.gz . && \
ossutil cp /tmp/vt-mymain.tar.gz oss://invest-assistant-v1/build/vt-mymain.tar.gz

# ECS 下载
cd ~/vibetrading-opencode-instruct && \
wget -O /tmp/vt-mymain.tar.gz "https://<your-oss-bucket>.<your-oss-endpoint>/build/vt-mymain.tar.gz" && \
mkdir -p vendor/Vibe-Trading && \
tar -xzf /tmp/vt-mymain.tar.gz -C vendor/Vibe-Trading/ && \
VT_SOURCE=vendor/Vibe-Trading ./build.sh --app --tag v3.2.0-mymain
```

### 11.4 ECS 踩坑要点

| 问题 | 解决方案 |
|------|---------|
| ARM64 本地不可构建 | 必须在 AMD64 ECS 上构建（Bun AVX 指令集需求） |
| GitHub clone 超时 | 使用 OSS 桥接 |
| PEP 668 保护 | 使用 `python3 -m venv` 创建虚拟环境 |
| playwright 下载慢 | `PLAYWRIGHT_DOWNLOAD_HOST=npmmirror` |
| Ubuntu 22.04 无 Python 3.12 | deadsnakes PPA |

---

## 12. 镜像仓库

### 12.1 阿里云容器镜像服务

推送目标由 `IMAGE_REGISTRY`（完整仓库路径）定义，**无 hardcode 兜底 registry**（v3.3.0 起 build.sh fail-fast，见 5.1）；地址与凭据存 `OpencodeAgent/.env`（gitignored，chmod 600，绝不入 tracked 树）。

| 镜像 | 地址 |
|------|------|
| 基础镜像 | `${IMAGE_REGISTRY}-base:latest`（`BASE_IMAGE_REGISTRY` 可覆盖） |
| App 镜像（示例） | `${IMAGE_REGISTRY}:v3.17.0-upstream-align-20261102` |

构建默认无 hardcode 兜底 registry；下表是已交付产物的实际地址，命令示例中的 tag 按当前交付替换。

当前交付（2026-12-18）：

| 项 | 值 |
|------|------|
| Tag | `v3.25.0-upstream-align-20261218`（linux/amd64） |
| 源码 | `mymain` `da4f72e9c`（上游 `9aeed407c` → `9755ac94c` 对齐 merge `55020e350`，+279 commit / 270 非 merge；Paper 日频账本重构 + Research Desk + 调度收拢；F15 重新接缝到 `src/paper/matching/`，memory 旧栈/strategy_store/strategy_discovery 恢复共存） |
| 主仓 | `registry.cn-huhehaote.aliyuncs.com/gm_1/opencode:v3.25.0-upstream-align-20261218` |
| 副本 | `registry.cn-hangzhou.aliyuncs.com/jiefengnewsv2/opencode:v3.25.0-upstream-align-20261218` |
| Digest | 双仓同 digest `sha256:413438c0356998eaaf5a0c4b1fac8fcbdba014866c5d725d82ad31d97778508f`（image ID / config digest `sha256:1f667d763ca9…`，远端 manifest 双仓复核一致） |
| 运行时 | opencode **1.19.6** + OMO **5.1.88**（沿用 v3.24.x base，未升级）；VT MCP 面 **88/93**（上游 paper 收拢 paper_account/paper_trade，F15 portfolio 骑 paper_trade(action) 不新增工具） |
| 预烘 / 预加载 | `@opencode-ai/plugin` 三目录、`oh-my-openagent@5.1.88` 双 scope 缓存、native `omo.jsonc`、SKILLS 18 条目、`models.json` 在位；`OPENCODE_DISABLE_MODELS_FETCH=1`；构建期 VT MCP import OK + compileall + ECharts vendor 双副本门 PASS（sha256 `659dafd219f4…`，1121884 bytes） |
| 启动就绪 | `check_startup_readiness.sh`（`OFFLINE=1`、预算 300s、`REQUIRE_IMAGE=1`）PASS：listening 6.5s、`/config` 200 24.8s、MCP 28.1s、entry listening 6.7s、entry `/health` 200 29.3s；vendor 断言 PASS（无 VENDOR REPAIR FIRED）。与 v3.24.1 同口径无启动回归 |
| 验证 | 全量 30344 passed / 97 failed / 345 skipped（97 全数归因零未归因新增回归）；聚焦 memory 409/3+95、CH 171/11、portfolio 512/8、pin 122、前端 84；债务 D8（上游正确性门 vs 本地夹具）+ D6 增量（F15 oneOf catalog 尺寸）登记 |

### 12.2 推送镜像

```bash
# 一次性登录目标 registry（凭据在 OpencodeAgent/.env；仓库受 IP 白名单保护，
# 推送 denied/timeout 时不重试轰炸，转人工处理）
docker login <registry-host>

# 推荐：构建并推送（IMAGE_REGISTRY 解析顺序：环境变量 → OpencodeAgent/.env）
./build.sh --app --tag v3.17.0-upstream-align-20261102 --push

# 手动推送（等效）
docker tag opencode-serve:v3.17.0-upstream-align-20261102 "${IMAGE_REGISTRY}:v3.17.0-upstream-align-20261102"
docker push "${IMAGE_REGISTRY}:v3.17.0-upstream-align-20261102"
```

#### L1 source-integrity RC（2026-11-15）

| 项 | 值 |
|---|---|
| 状态 | 未提交工作树候选（非正式 release；无 Git commit/tag） |
| 镜像 | `registry.cn-huhehaote.aliyuncs.com/gm_1/opencode:v3.19.0-l1-source-integrity-rc1-20261115` |
| Digest | `sha256:0464f4ff4ce7b42a6d2764488be7e1de9258f04c39c366e807474139d8917a28`（远端 manifest 已复核） |
| Image ID | `sha256:c5776df26125148dc529db72a1b227b1a1a2591507bd6ba2a98455f58865da87` |
| 源码 | HEAD `084207fb` + 已审阅未提交工作树；vendor 2363 文件逐字节一致；manifest SHA-256 `1170908de27a59f7d91939888e684ca1d323a317f279536bf9d899eac1fb5025` |
| 验证 | 宿主机相关回归 795 passed / 9 skipped / 1 deselected；镜像内离线 74 passed；独立 L1 gate APPROVE |
| 离线启动 | `/config` 23.9s、VT MCP 27.8s、strategy `/health` 32.8s；`check_startup_readiness.sh` PASS（预算 300s） |

### 12.3 拉取镜像

```bash
docker pull "${IMAGE_REGISTRY}:v3.17.0-upstream-align-20261102"
```

---

## 13. 故障排查

### 13.1 容器启动失败

```bash
# 查看完整日志
docker logs opencode-web 2>&1 | tail -50

# 常见问题：
# - "opencode.json rendered" 失败 → 检查 Jinja2 模板是否正确
# - "VT MCP server import failed" → 检查 /opt/vibe-trading/agent/ 是否存在
# - "ClickHouse unreachable" → 检查 CLICKHOUSE_HOST 和网络连通性
```

### 13.2 记忆未写入

```bash
# 1. 检查环境变量
docker exec opencode-web env | grep VT_MEMORY

# 2. 检查目录权限
docker exec opencode-web ls -la /workspace/.vt-memory/

# 3. 检查 middleware 注册
docker exec opencode-web /opt/venv/bin/python3 -c "
import sys; sys.path.insert(0, '/opt/vibe-trading/agent')
from mcp_server import mcp
print('Middleware:', [m.__class__.__name__ for m in mcp._middleware])
"
# 预期: Middleware: ['MemoryGuardMiddleware']
```

### 13.3 ClickHouse 连接失败

```bash
# 测试连通性
docker exec opencode-web curl -s "http://${CLICKHOUSE_HOST}:${CLICKHOUSE_PORT}/ping"

# 检查配置
docker exec opencode-web cat /home/opencode/.opencode/opencode.json | python3 -m json.tool | grep -A5 CLICKHOUSE
```

### 13.4 内存不足

```bash
# 调整 docker-compose.yml 内存限制
# deploy.resources.limits.memory: 6G → 8G

# 或调整 OMO 并行度
# config/oh-my-openagent.json 中 max_concurrent_agents
```

### 13.5 镜像拉取慢

```bash
# 配置 Docker 镜像加速器
# /etc/docker/daemon.json
{
  "registry-mirrors": ["https://<your-mirror>.mirror.aliyuncs.com"]
}
```

---

## 14. 维护与升级

### 14.1 升级 App 镜像

```bash
# 1. 拉取最新镜像
docker pull registry.cn-hangzhou.aliyuncs.com/<your-registry-namespace>/opencode-serve:latest

# 2. 更新 docker-compose.yml 中的 tag

# 3. 重启
docker compose down && docker compose up -d

# 4. 验证
docker compose logs -f
```

### 14.2 升级基础镜像

基础镜像极少变更，仅当以下情况需重建：

- 新增系统级依赖（apt 包）
- 新增 Python 预装包
- 新增 Node.js 全局包
- Ubuntu 安全更新

```bash
./build.sh --base --tag latest --push
```

### 14.3 数据备份

```bash
# 备份记忆数据
tar -czf vt-memory-backup-$(date +%Y%m%d).tar.gz volumes/vt-memory/

# 备份 cron 状态
tar -czf cron-state-backup-$(date +%Y%m%d).tar.gz volumes/cron-state/

# 备份分析报告
tar -czf analysis-backup-$(date +%Y%m%d).tar.gz volumes/analysis/  # 如挂载
```

### 14.4 清理

```bash
# 清理旧镜像
docker image prune -a --filter "until=72h"

# 清理日志
docker exec opencode-web find /workspace/cron_jobs/logs -mtime +30 -delete

# 清理 Docker 构建缓存
docker builder prune
```

---

## 附录 A：端口映射

| 端口 | 服务 | 说明 |
|------|------|------|
| 4096 | OpenCode Web Server | HTTP API + WebSocket |

## 附录 B：文件路径速查

| 路径 | 说明 |
|------|------|
| `/opt/venv/` | Python 虚拟环境 |
| `/opt/vibe-trading/` | Vibe-Trading 源码（editable install） |
| `/opt/vibe-trading/agent/mcp_server.py` | VT MCP Server 入口 |
| `/opt/vibe-trading/agent/src/memory/memory_guard.py` | MemoryGuard Middleware |
| `/workspace/.opencode/opencode.json.tmpl` | OpenCode 配置模板 |
| `/home/opencode/.config/opencode/skills/` | 13 个 Skill（全局配置目录；镜像不提供项目级副本，因此挂载 `/workspace` 不影响 skill 能力） |
| `/workspace/scripts/` | 量化分析脚本 |
| `/workspace/cron_jobs/` | 周期任务管理 |
| `/workspace/analysis/` | 分析报告输出 |
| `/home/opencode/.vibe-trading/reports/` | 手工 HTML 导出归档 |
| `/home/opencode/.vibe-trading/runs/` | 回测运行目录（控制面可见） |
| `/workspace/tmp/` | 临时文件 |
| `/workspace/.vt-memory/` | VT 记忆存储 |
| `/home/opencode/.opencode/opencode.json` | 运行时配置（由 entrypoint 渲染） |

## 附录 C：构建时序

```
1. Dockerfile.base (1次 / 极少)
   ├── Ubuntu 22.04
   ├── Python 3.12 (deadsnakes)
   ├── Node.js 20
    ├── OpenCode CLI (pin opencode-ai@1.19.6)
   ├── pip 预装包
   ├── playwright + chromium
   └── opencode 用户

2. Dockerfile (每次部署)
   ├── FROM opencode-serve-base:latest
   ├── Vibe-Trading mymain (editable install)
   ├── VT MCP import 构建期门禁
   ├── OMO plugin 预烘焙 (npm install → ~/.cache/opencode/packages/oh-my-openagent@${OMO_VERSION})
   ├── @opencode-ai/plugin SDK 预烘焙 (~/.config/opencode 与 ~/.opencode 两处，可 PREBAKE_PLUGIN_SDK=0 关闭)
   ├── models.json 预烘焙 (curl models.opencode.ai/api.json)
   ├── 项目文件 (configs, skills, scripts)
   └── entrypoint.sh

3. entrypoint.sh (容器启动)
   ├── 激活 venv
   ├── 设置 VT_MEMORY 环境变量
   ├── 修复 venv symlinks
   ├── 渲染 opencode.json (Jinja2)
   ├── 探测 ClickHouse 连通性
   ├── 校验 OMO 插件预烘焙缓存存在
   ├── 验证 VT MCP Server 可导入 (SKIP_VT_VERIFY=1 可跳过)
   ├── 启动 opencode serve
   └── 后台预热请求 (首次 bootstrap 移出用户路径)
```

---

> **文档版本**: 1.2  
> **适用镜像**: opencode-serve:v3.2.0-mymain  
> **维护者**: Sisyphus via OpenCode  
> **最后更新**: 2026-09-29