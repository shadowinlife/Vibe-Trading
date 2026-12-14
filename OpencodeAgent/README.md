# OpencodeAgent — opencode-serve harness

Docker build project for `opencode-serve` — OpenCode Web Server with Vibe-Trading AI, configured for Chinese A-share quantitative research with ClickHouse data warehouse.

> Since 2026-08-17 this harness is managed inside the Vibe-Trading `mymain`
> branch as `OpencodeAgent/` (personal-deployment capability, not upstreamed).
> The original standalone repo `shadowinlife/vibetrading-opencode-instruct`
> is archived; this directory is the source of truth.
>
> The VT baseline and upstream alignment are tracked in
> `docs/IMAGE-MANUAL.md`. `AGENTS.md` deliberately does not pin a commit, so
> harness instructions cannot go stale after a rebase.

## Overview

This project packages the OpenCode Web Server research environment into a reproducible Docker image. It extends the base `opencode-serve` image with:

- **OpenCode CLI** (pinned in `Dockerfile.base`, currently 1.19.6) + **OMO (oh-my-openagent) plugin** (pinned via `OMO_VERSION`, currently 5.1.88, pre-baked into the plugin cache)
- **17 OpenCode skills**: data-warehouse (ClickHouse heavy queries), semantic-layer (ClickHouse semantic catalogue and table/result decision rules; read before querying), escape-top-microstructure (top-detection signals), strategy-library (public strategy/knowledge/indicator library with bundled `library/` data, search-before-answer routing and citation discipline, MIT), html-report (default research/analysis report HTML renderer with RM upload delivery; backtest reports stay on the control plane), frontend-design (design-direction companion for html-report, Apache-2.0), web-design-guidelines (post-build UI QA companion, MIT), generate-interactive-business-report (adaptive spec→renderer engine for any-shape standalone HTML reports, AjjayK, Apache-2.0), intake (clarification routing, slot defaults and parameter compile table, loaded on demand), periodic-execution (cron), research-scenarios (scenario playbooks A-F, loaded on demand), plus six external-evidence skills: ashare-filings (定期报告全文), ashare-events (临时公告), ashare-risk (监管处罚), ashare-ir (机构调研), ashare-research (券商研报), ashare-policy (gov.cn 行业政策)
- **Full AGENTS.md** (423 lines, always loaded): an 8-artifact product index, a scenario-based VT capability map, all 30 swarm presets grouped by use case, behavior instructions for 6 scenarios (A through F), a 4-class request router, the mandatory strategy-library routing section and anti-hallucination discipline; the clarification protocol now lives in the `intake` skill, not in this file
- **Quantitative scripts**: market microstructure, multi-layer screening, realtime quote adapter (backtest / Chanlun / agent memory now provided by Vibe-Trading built-ins)
- **Cron job infrastructure** with CLI management and DingTalk/email notification

## Quick Start

### Prerequisites

- Docker 20.10+
- DashScope API key (for LLM inference)
- ClickHouse instance (for data warehouse)

### Build

```bash
# From the Vibe-Trading repo root (mymain branch):
cd OpencodeAgent
./build.sh            # vendors ../ (the Vibe-Trading tree) and builds the image
```

### Configure

```bash
cp .env.example .env
# Edit .env with your credentials
```

### Run

```bash
docker compose up -d
# Access at http://localhost:4096
```

## Directory Structure

```
OpencodeAgent/
├── Dockerfile                  # Multi-stage build (13 steps)
├── build.sh                    # Build script
├── docker-compose.yml          # Docker Compose deployment
├── entrypoint.sh               # Container entrypoint (Jinja2 config render + ClickHouse probe)
├── .env.example                # Environment variable template
├── AGENTS.md                   # Agent behavior instructions
│
├── config/                     # OpenCode configuration
│   ├── command/                # Slash commands discovered at /workspace/.opencode/command/ at runtime
│   │   ├── checkup.md          # /checkup: 个股体检 (scenario A)
│   │   ├── screen.md           # /screen: 选股清单 (scenario E)
│   │   ├── backtest.md         # /backtest: 策略回测 (scenario B)
│   │   └── review.md           # /review: 交易复盘 (scenario B2)
│   ├── opencode.json.tmpl      # Jinja2 template (rendered at runtime with ClickHouse creds)
│   ├── render_config.py        # Config renderer: template + tool governance manifest → opencode.json
│   ├── oh-my-openagent.json    # All agents: deepseek-v4.1-flash-1017; high/max reasoning tiers
│   ├── tui.json                # TUI plugin configuration
│   ├── package.json            # OpenCode plugin dependencies
│   └── vibe-trading-tools.json # Tool governance manifest (disabled VT tools → permission denies)
│
├── skills/                     # OpenCode skills (17) — installed to the global config dir, not /workspace
│   ├── data-warehouse/         # ClickHouse query interface (query_warehouse, list_tables)
│   ├── strategy-library/       # Public strategy library: SKILL.md + bundled library/ (entries + library.py, MIT)
│   ├── html-report/            # Default research-report HTML renderer (ECharts + RM upload delivery; backtests stay on the control plane)
│   ├── frontend-design/        # Design-direction companion for html-report (vendored, Apache-2.0)
│   ├── web-design-guidelines/  # Post-build UI QA companion (vendored, MIT)
│   ├── generate-interactive-business-report/  # Adaptive spec→renderer engine for any-shape HTML reports (vendored, Apache-2.0)
│   ├── intake/                 # Clarification routing, slot defaults and parameter compile table
│   ├── periodic-execution/     # Cron job management (manage.py, notifier)
│   ├── escape-top-microstructure/ # A-share top-detection signals
│   ├── research-scenarios/     # Scenario playbooks A–F (on-demand, offloaded from AGENTS.md)
│   ├── _lib/nanofetch/         # Shared retry / slicing / result envelope for ashare-* (not a skill)
│   └── ashare-{filings,events,risk,ir,research,policy}/  # Script-backed external-evidence skills
│
├── tests/                      # Config assembly tests (render / governance / budget guards)
│
└── workspace/                  # Runtime files
    ├── pyproject.toml
    ├── scripts/                # Core computation engines
    │   ├── microstructure/     # Market microstructure (escape top, concentration, margin, flow)
    │   ├── screening/          # 3-layer stock screening (fundamental, narrative, flow)
    │   ├── realtime/           # Quote adapter + signal scanner
    │   └── vibe_bridge/        # Vibe-Trading adapter (22 signal builders)
    └── cron_jobs/              # Periodic task management
        ├── manage.py           # CLI management tool
        ├── notifier.py         # DingTalk/email notification
        ├── trigger.sh          # Cron invocation entry point
        ├── registry.json       # Task registry (example)
        └── watchlist.json      # Watchlist configuration (example)
```

## Skills Reference

### 1. `data-warehouse` — ClickHouse Heavy Queries

Query interface for the ClickHouse A-share warehouse (`query_warehouse(sql)` / `list_tables()`). Demoted to the heavy-query channel: interactive SQL prefers the VT built-in `ch_*` semantic-layer tools; use this only for results beyond their limits (>500 rows, large aggregations).

### 2. `html-report` — Research Report HTML Delivery

Default delivery renderer for research/analysis reports: generates a standalone interactive HTML with ECharts and uploads it through RM (the user does not need to ask for "HTML"); also serves explicit standalone-export requests. Backtest reports are rendered by the control plane from `run_dir`, never by this skill. Templates: backtest, Alpha158, fundamental analysis, Chanlun, signal, screening, markdown conversion. Report shapes outside those fixed templates compose through the sibling `generate-interactive-business-report` engine (validated JSON spec → one self-contained HTML, A-share theme `theme.ashare.json` with red=up / green=down), then deliver through the same upload path. Delivery: `scripts/reports/upload_report.py` uploads the self-contained HTML to the Resource Manager via STS and prints a clickable `report_url` (contract: `skills/html-report/docs/report-delivery.md`). Design companions: `frontend-design` before building, `web-design-guidelines` as the QA pass.

### 3. `periodic-execution` — Cron Job Management

Manages periodic strategy execution via `cron_jobs/manage.py`. Supports register/pause/resume/remove tasks with DingTalk/email notification.

### 4. `escape-top-microstructure` — A-share Top-Detection Signals

Market-top warning framework over `workspace/scripts/microstructure/`: ~15 signal families, 7-gate validation, RED/YELLOW/GREEN ensemble verdicts via `escape_top_cli --preset strong|balanced|early|extended`. Only `margin_divergence` and `volatility_atr_expansion` are currently VALIDATED; every signal must be reported with its validation classification.

### Slash Commands

The four commands live in `config/command/`, are copied to `/workspace/.opencode/command/` at build time, and are discovered from that path at runtime, so no model-side registration is needed:

- `/checkup`: 个股体检 (scenario A), takes a ticker or company name.
- `/screen`: 选股清单 (scenario E), takes a style or screening condition.
- `/backtest`: 策略回测 (scenario B), takes a strategy or signal description.
- `/review`: 交易复盘 (scenario B2), takes a trade-journal file path.

## Scripts Reference

> **Post-migration state**: `scripts/backtest/` (Walk-Forward engine), `scripts/chanlun/`, `scripts/memory/` and `scripts/experiment/` have been REMOVED, replaced by Vibe-Trading built-ins:
>
> - **Backtest** → VT backtest engine (`backtest` tool) + `scripts/vibe_bridge/` for custom signals
> - **Chanlun (缠论)** → VT `chanlun` skill
> - **Agent memory** → VT memory lifecycle (F1–F4: save / recall / reinforce / reflect)

### `scripts/microstructure/` — Market Microstructure

30+ modules: escape top预警, concentration, margin/borrow divergence, flow analysis, breadth, macro indicators, validation. Data layer now reads ClickHouse via the VT connector.

### `scripts/screening/` — Multi-Layer Stock Screening

Three-layer pipeline: fundamental (ROE, growth, OCF), narrative momentum (concept heat, research coverage), capital flow resonance. Data sourced from ClickHouse.

### `scripts/realtime/` — Real-Time Data

Unified quote adapter (tushare/akshare/yfinance) and real-time signal scanner, running alongside VT market-data federation.

### `scripts/vibe_bridge/` — Vibe-Trading Adapter

Adapter between the local scripts and the VT backtest engine. Hosts the 22 signal builders relocated from the former `scripts/backtest/` engine (`SIGNAL_REGISTRY` in `signal_builders/`).

## Cron Jobs

### Management CLI

```bash
python cron_jobs/manage.py list              # List all tasks
python cron_jobs/manage.py add --name "..." --cron "..." --prompt "..."  # Register
python cron_jobs/manage.py pause <task_id>   # Pause
python cron_jobs/manage.py resume <task_id>  # Resume
python cron_jobs/manage.py remove <task_id>  # Remove
```

### Key Rules

1. Every execution must send notification (DingTalk) — no conditional notification
2. Notification must include execution date (YYYY-MM-DD)
3. Use `opencode run --attach <url>` to trigger agent execution (not `curl POST /session`)
4. New tasks auto-schedule a 5-minute test cron; verify with `manage.py verify-test`

## Environment Variables

| Variable | Required | Description |
|----------|----------|-------------|
| `DASHSCOPE_API_KEY` | Direct mode only | DashScope API key for VT LangChain/swarm. In proxy mode the entrypoint bridges `LLM_API_KEY` -> `DASHSCOPE_API_KEY` automatically; an explicit value always wins |
| `LLM_BASE_URL` | No | RM LLM proxy endpoint; non-empty enables proxy mode (opencode provider options + VT credential bridge) |
| `LLM_API_KEY` | No | Sandbox-to-proxy credential; in proxy mode bridged to `DASHSCOPE_API_KEY`, and `LLM_BASE_URL` to `DASHSCOPE_BASE_URL`, so VT swarm uses the same proxy endpoint |
| `OPENCODE_SERVER_PASSWORD` | Yes | Web server password |
| `CLICKHOUSE_HOST` | Yes | ClickHouse host |
| `CLICKHOUSE_PORT` | No | ClickHouse port (default: 8123) |
| `CLICKHOUSE_USER` | No | ClickHouse user (default: default) |
| `CLICKHOUSE_PASSWORD` | No | ClickHouse password |
| `CLICKHOUSE_DATABASE` | No | ClickHouse database (default: ashare) |
| `CLICKHOUSE_LLM_USER` | No | ClickHouse `llm_role` read-only user for the VT `ch_*` semantic-layer tools |
| `CLICKHOUSE_LLM_PASSWORD` | No | Password of the `llm_role` user; the 3 `ch_*` tools are unusable when unset, everything else works |
| `DINGTALK_WEBHOOK` | No | DingTalk robot webhook for notifications |
| `SMTP_HOST` / `SMTP_AUTH_CODE` | No | Email notification |

## Deployment

### docker-compose (Recommended)

```bash
cp .env.example .env   # Edit with your credentials
docker compose up -d
```

### Docker Run

```bash
docker run -d --name opencode-web -p 4096:4096 \
  --env-file .env \
  -v ./volumes/cron-state:/workspace/cron_jobs/state \
  -v ./volumes/cron-logs:/workspace/cron_jobs/logs \
  opencode-serve:latest
```

## Build

Two-image build: `Dockerfile.base` (Ubuntu 22.04 + Python 3.12 + Node 20 + the pinned OpenCode CLI; rebuild rarely) and `Dockerfile` (`FROM opencode-serve-base:latest`; vendors the committed mymain tree via `git archive` and pre-bakes the OMO plugin cache). Upgrade SOP: bumping the OpenCode pin rebuilds base+app; bumping `OMO_VERSION` must stay verbatim-identical in `Dockerfile`, `config/opencode.json.tmpl`, `config/tui.json` and the `entrypoint.sh` fallback. Cross-architecture builds go through the standard `--platform` flag (`docker build --platform linux/amd64 ...`, or `DOCKER_PLATFORM=linux/amd64 ./build.sh`); the legacy `Dockerfile.amd64` (PyPI-based, pre-vendor) was removed as dead, stale configuration.

## License

- `skills/strategy-library/` — vendored from [shadowinlife/vibetrading-strategy-library](https://github.com/shadowinlife/vibetrading-strategy-library) (commit d63c777), MIT (LICENSE included in `library/`); SKILL.md verbatim, repo root bundled as `library/` (entries + library.py + tests); AGENTS.md routing section inserted from its `docs/agents-patch.md`
- `skills/html-report/` — from [shadowinlife/vibetrading-html-report](https://github.com/shadowinlife/vibetrading-html-report); vendored ECharts build Apache-2.0 (see `skills/html-report/scripts/reports/assets/PROVENANCE.md`)
- `skills/frontend-design/` — vendored verbatim, Apache-2.0 (LICENSE.txt included)
- `skills/web-design-guidelines/` — vendored verbatim from vercel, v1.1.0, MIT
- `skills/generate-interactive-business-report/` — vendored from [AjjayK/interactive-business-report-generation-skill](https://github.com/AjjayK/interactive-business-report-generation-skill), Apache-2.0 (LICENSE + THIRD_PARTY_NOTICES.md included; bundled ECharts Apache-2.0, d3-derived portions BSD-3); local `theme.ashare.json` adds A-share red=up / green=down + CJK fonts
- Other components — see individual file headers