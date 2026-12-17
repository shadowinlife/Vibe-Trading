# RULES — A 股取数判定规则（agent 必读）

> 本文件是**行为契约**，不是表说明。表级说明见 `tables/<table>.md`，路由见 `INDEX.md`。
> 读不到数据时，**先按本文件判定，不要猜、不要静默换源、不要把近似值当官方值**。
> 库已扩到 **139 表 / 14 域**（2026-12-16）。单位口径权威来源是 `schema/clickhouse/comments.yaml`。

---

## R1. 先判资产类别，再选表

| 用户说的是什么 | 判定 | 行情表 | 估值表 |
|---|---|---|---|
| 股票名/6 位代码 + `.SZ/.BJ`，或 `6xxxxx.SH`、`0xxxxx.SZ`、`3xxxxx.SZ`、`8xxxxx.BJ` | 个股 | `stk_factor_pro` | `stk_factor_pro` / `stk_daily_basic`（pe/pe_ttm/pb） |
| ETF/LOF：`15/16/50/51/52/56/58` 开头的 6 位 + `.SH/.SZ` | 基金 | `fund_daily` | **无**（问跟踪指数，见 R2/R3） |
| 指数：`000xxx.SH`、`399xxx.SZ`、`899xxx.BJ` | 指数 | `idx_factor_pro` | `idx_dailybasic`（仅 15 指数宇宙，见 R3） |
| 板块（BK / `.TI` / 通达信 / 申万 / 中信代码） | 板块 | `idx_daily_dc` / `idx_ths_daily` / `idx_tdx_daily` / `idx_sw_daily` / `idx_ci_daily` | 部分有 pe/pb（`idx_sw_daily`），多数**无** |
| 可转债：`11x/12x` 开头 + `.SH/.SZ` | 可转债 | `cb_daily` | **无**（条款查 `cb_basic`） |

**后缀决定一切**：`000001.SZ` 是平安银行（个股），`000001.SH` 是上证指数（指数）。不要用 6 位数字本身判断。

```sql
-- 不确定名称对应哪个代码时，先解析，不要靠记忆
SELECT ts_code, name FROM stk_info WHERE name LIKE '%关键词%';   -- 个股
SELECT ts_code, name FROM idx_info WHERE name LIKE '%关键词%'
  AND (ts_code LIKE '%.SH' OR ts_code LIKE '%.SZ');               -- 指数
```

> `idx_info` 里有 8000 条，含大量 `.CSI` 外币/全收益变体（`000688USD07.CSI`）。**必须锚定 `.SH/.SZ`**，否则会选到同名外币指数。
> 基金净值（不是价格）查 `fund_nav`（`nav_date` 维度）；基金持仓查 `fund_portfolio`；份额查 `fund_share` / `etf_share_size`。

---

## R2. ETF 需要指数：先查库内映射，再推断

库内**已有** ETF→跟踪指数映射，按以下顺序，**不得跳步**：

1. **查 `dim_etf_index_map`**（seed：9 条人工已核验 + `fund_benchmark` 文本匹配，含 `confidence`）。命中即用，注明"映射来源：semantic-layer 已核验表"；`confidence` 低的需交叉核验。
2. **查 `etf_index`**（上游官方口径快照，`indx_name`/`indx_csname`）。与 `dim_etf_index_map` 互补，官方口径优先用于披露。
3. **用 ETF 名称推断**：`fund_daily` 只有代码没有名称，需先用外部工具（`search_symbol`）或 `fund_info`/`etf_basic` 拿到全称，再按关键词到 `idx_info` 匹配（锚定 `.SH/.SZ`）。
4. **匹配不上就停下**，向用户确认指数代码。不要拿"科创50"直接去猜 `000688.SH` 之外的东西，也不要用 `.CSI` 变体顶替。

### R2.1 已核验映射（均存在于 `idx_factor_pro`，已并入 `dim_etf_index_map`）

| ETF | 名称 | 跟踪指数 | 指数名称 |
|---|---|---|---|
| `510300.SH` | 华泰柏瑞沪深300ETF | `000300.SH` | 沪深300 |
| `510500.SH` | 南方中证500ETF | `000905.SH` | 中证500 |
| `512100.SH` | 南方中证1000ETF | `000852.SH` | 中证1000 |
| `588000.SH` | 华夏上证科创板50成份ETF | `000688.SH` | 科创50 |
| `588080.SH` | 易方达上证科创板50成份ETF | `000688.SH` | 科创50 |
| `159915.SZ` | 易方达创业板ETF | `399006.SZ` | 创业板指 |
| `510050.SH` | 华夏上证50ETF | `000016.SH` | 上证50 |
| `512880.SH` | 国泰中证全指证券公司ETF | `399975.SZ` | 证券公司 |
| `512690.SH` | 鹏华中证酒ETF | `399987.SZ` | 中证酒 |

**未解析的（必须停下问）**：`512480.SH`（半导体）、`515000.SH`（科技龙头）、`516160.SH`（新能源）等——基准指数不在 `.SH/.SZ` 命名空间或不在 `idx_factor_pro` 内。

---

## R3. 估值缺失时的降级阶梯（禁止越级）

问「科创50ETF / 科创50 的 PE、PB」时，按顺序：

**第 1 级：官方指数估值 `idx_dailybasic`**

```sql
SELECT trade_date, pe, pe_ttm, pb
FROM idx_dailybasic
WHERE ts_code = '000688.SH'
ORDER BY trade_date DESC LIMIT 1;
```

先看两个前置条件，任一不满足就降到第 2 级：

- 该代码在表里存在（本表只覆盖**固定 15 个指数宇宙**，不是全指数；不在宇宙内的代码查不到）；
- 最新日期在 SLA 内（先按 R5.1 探水位，不要假设它一定新鲜或一定停更）。

**第 2 级：成分股加权近似（必须披露覆盖率）**

```sql
WITH w AS (
  SELECT con_code, weight
  FROM idx_weight
  WHERE index_code = '000688.SH'
    AND trade_date = (SELECT max(trade_date) FROM idx_weight WHERE index_code = '000688.SH')
)
SELECT
  count()                                                   AS covered_names,
  round(sum(w.weight), 2)                                   AS covered_weight_pct,
  round(sum(w.weight * f.pe_ttm) / nullIf(sum(w.weight), 0), 2) AS pe_ttm_weighted,
  round(sum(w.weight * f.pb)     / nullIf(sum(w.weight), 0), 2) AS pb_weighted,
  (SELECT max(trade_date) FROM idx_weight WHERE index_code = '000688.SH') AS weight_date,
  (SELECT max(trade_date) FROM stk_factor_pro)                            AS price_date
FROM w
JOIN stk_factor_pro f ON f.ts_code = w.con_code
WHERE f.trade_date = (SELECT max(trade_date) FROM stk_factor_pro)
  AND f.pe_ttm IS NOT NULL AND f.pb IS NOT NULL;
```

输出必须同时给出 4 个数：`covered_names` / `covered_weight_pct` / `weight_date` / `price_date`。
`covered_weight_pct < 90` 时，结论句必须写「加权近似，覆盖 X% 权重，不等于指数官方估值」。
`idx_weight` 是 **index_code 驱动**：股票指数权重仅**月末**发布（取最新月末快照），CSI H 系（债券/策略）仍日频；`trade_date` 为 String，过滤需 `toDate()`。**不得省略覆盖率与快照日期这句话**。

**第 3 级：明确拒答**

若第 2 级覆盖率过低（< 50%）或成分估值缺失，直接回答：
「库里没有该指数的估值数据，且成分股权重覆盖不足，无法给出可靠 PE/PB」，并给出可补数路径（`idx_dailybasic` 回补 / 扩大指数宇宙）。**不得用板块估值、同类指数估值或历史均值替代。**

**ETF 本身永远没有 PE/PB**：`fund_daily` 只有价格。问 ETF 估值 = 问其跟踪指数的估值（走上面三级），或问成分股加权。

---

## R4. 问题范围过大（覆盖多个指数 / 全市场）

触发条件：用户说「所有指数」「哪些指数便宜」「全市场估值」「行业排名」等未指定标的集合的问法。

处理：

1. **先定义宇宙**，不要隐式全表扫。默认规模指数宇宙：
   `000300.SH`、`000905.SH`、`000852.SH`、`000016.SH`、`000688.SH`、`399006.SZ`。
2. **报覆盖率**：其中有多少个能拿到估值（`idx_dailybasic` 只覆盖固定 15 个指数宇宙，宇宙外代码可用数可能为 0）。
3. **按覆盖率决定动作**：
   - ≥ 80%：可以排名，但标注"宇宙 = 上述 N 个，截至 <日期>"；
   - 50%–80%：只给覆盖到的，逐条标注缺失项；
   - < 50%：拒绝排名，改为"列出可算的标的 + 说明为什么不能做全市场排名"。
4. **禁止**：静默抽样、用板块指数冒充标准宽基指数（`idx_daily_dc` 是 BK 代码）、用 `idx_quote_dc` 的板块涨跌代表宽基指数。

行业类问题：`idx_sw_classify` 是**纯分类字典**（无日期、无涨跌幅），不能算行业涨幅；正确路径是 `idx_sw_daily`（行业日线，注意其涨跌幅列名仍是 `pct_change`），或 `idx_sw_member_all` 展开成分股 → `stk_factor_pro` 聚合。行业景气/拥挤度可直接查 `industry_prosperity_median` / `industry_congestion`（管道自算派生量，需披露口径）。

---

## R5. 空结果的四分法（不要一句「没有数据」）

| 症状 | 判定 | 下一步 |
|---|---|---|
| 表存在但该代码 0 行 | **错表** | 按 R1 换表（最常见：ETF 查了 `stk_factor_pro`、指数查了 `stk_factor_pro`） |
| 代码在表里但区间内 0 行 | **区间无数据** | 放宽区间，或该标的当时未上市/已退市；周/月线仅周末/月末有数据（R10） |
| 表有数据但最新日期落后 | **停更/发布节奏** | 查 R5.1 水位 + R10 发布节奏；结论里标注日期，不得当"今日数据" |
| 表整体 0 行 | **未同步/被排除** | 查 `table_sync_state`，区分脱管与同步失败 |

### R5.1 空结果必做的两次探测

```sql
-- 1) 这张表到底有没有这个标的 / 最新到哪天
SELECT count() AS n, max(trade_date) AS latest
FROM <table> WHERE ts_code = '<code>';

-- 2) 是"没同步"还是"同步失败"
SELECT target_table, dimension_type, dimension_value, is_sync, rows_written,
       substring(error_message, 1, 80) AS err, updated_at
FROM table_sync_state
WHERE target_table = '<table>'
ORDER BY updated_at DESC LIMIT 5;
```

判定：
- `n = 0` 且 `table_sync_state` **无任何记录** → 该表**没被纳入同步体系**（脱管），不是当天失败；
- `n > 0` 但 `latest` 远早于 `trade_calendar` 的应有交易日 → **停更或发布节奏**，按 R6/R10 标注（先排除周/月线、月度发布、seed 停更等结构性原因）；
- `table_sync_state` 有 `is_sync=0` 且 `err` 非空 → **同步失败**，引用错误原文。

---

## R6. 过期数据必须显式标注

任何查询结果，只要 `max(trade_date)` 落后于「应有交易日」超过该表 SLA，结论第一行必须写：

> 数据截至 `<max(trade_date)>`（落后 `<N>` 个交易日，超过 SLA `<S>` 天）

「应有交易日」用 `trade_calendar`：

```sql
SELECT max(cal_date)
FROM trade_calendar
WHERE is_open = 1 AND cal_date <= today();
```

**禁止**：把历史估值说成"当前估值"；把已停更的 `macro_slb_len`（水位永久停在 2025-07-25）说成"最新"。
**注意**：落后超 SLA 不一定是故障——先按 R10 排除周/月线、月度/季度发布、月末权重、seed 停更等结构性节奏，再下"停更"结论。

---

## R7. 列名与单位：跨表不要照抄

**涨跌幅 `pct_chg` 已统一**：所有 `stk_*` 日线/周线/月线与改名后的 `idx_*`（`idx_daily_dc`、`idx_factor_pro`、`idx_quote_dc`、`stk_moneyflow_ths`、`stk_top_list`）都用 `pct_chg`。旧 `pct_change` 列名在这 5 表已废弃，硬编码会读空。**仍有例外，不要一刀切**：

| 表 | 涨跌幅列名 | 说明 |
|---|---|---|
| 多数 `stk_*` / `idx_*` | `pct_chg` | 百分值（12.5 = 12.5%） |
| `stk_weekly` / `stk_monthly` | `pct_chg` | **原始小数（ratio），×100 才是 %**，与日线不同 |
| `idx_sw_daily` | `pct_change` | 申万行业日线**未改名**，仍是旧列名 |
| `stk_moneyflow_mkt_dc` | `pct_change_sh` / `pct_change_sz` | 大盘沪深两市，分列 |
| `stk_ggt_top10` | `p_change` | 港股通十大成交，旧列名 |

| 语义 | 个股日线（`stk_daily`/`stk_factor_pro`） | 备注 |
|---|---|---|
| 成交量 | `vol`（手，1 手=100 股） | 集合竞价 `stk_auction_open`/`stk_auction_close` 的 `vol` 是**股**；`idx_ci_daily` 的 `vol` 是**万股** |
| 成交额 | `amount`（千元） | 资金流/可转债/板块另有口径，见 R9 |

- `stk_factor_pro.close` **不复权**，`close_hfq` 后复权；`idx_factor_pro` / `fund_daily` **只有不复权 close**。
- 因此：指数/ETF 的多年收益只能表述为**价格收益**；要全收益必须叠加分红事件（`stk_dividend`，仅个股）或用复权因子（`stk_adj_factor` / `fund_adj`）。
- 单位未登记的列，先看 `tables/<table>.md` 的列注释；仍无注释时，**在结论里写"单位未登记"**，不要默认。
- **日期列类型以 `ch_describe_table` 为准，仓库快照可能滞后于库**：`fund_daily.trade_date` 已由 `String`(YYYYMMDD) 漂移为 `Date`。日期过滤统一写成 `toDate(trade_date) >= toDate('2025-04-30')`，两种形态都成立；不要按快照里的类型硬编码日期字面量或省略 `toDate()`。

---

## R8. 禁止事项（硬性）

1. 禁止编造数据、用相邻日期/相邻标的替代、把近似值写成官方值。
2. 禁止静默换源：从 ClickHouse 换到网络源必须在结论里写明「数据源 = X，原因 = Y」。
3. 禁止用 `idx_daily_dc` / `idx_quote_dc`（BK 板块）代表标准宽基指数。
4. 禁止用 `stk_top_inst` 声称"全部席位"（只有每边前 5 名）。
5. 禁止把 `stk_moneyflow_hsgt.north_money`（2024-08-19 后为成交额，百万元）当净流入。
6. 禁止对 `stk_cyq_chips` 做无窗整段拉取（15 天窗口限窗采集，历史覆盖有限）。
7. 禁止把周/月线 `pct_chg`（原始小数）当百分值，禁止把已废弃的 `pct_change` 照抄到已改名的 5 表。
8. 禁止跨资金流表照抄金额单位（万元/亿元/元/百万元混用，见 R9）。

---

## R9. 单位口径：资金流三套单位 + 市值/成交额陷阱（最高优先级）

金额单位**以 `comments.yaml` 为权威**，生产旧目录对板块资金流误标万元，已纠正。换算到元：

| 表 | 金额列单位 | ×factor→元 |
|---|---|---|
| `stk_moneyflow` / `stk_moneyflow_dc` / `stk_moneyflow_ths` | 万元 | ×10000 |
| `stk_moneyflow_ind_dc`（东财板块） | **元 (yuan CNY)** | ×1 |
| `stk_moneyflow_ind_ths` / `stk_moneyflow_cnt_ths`（同花顺行业/概念） | **亿元** | ×1e8 |
| `stk_moneyflow_hsgt`（北向/南向） | 百万元 | ×1e6（输出 million CNY factor 1） |
| `stk_hsgt_top10` / `stk_ggt_top10` | 元 | ×1 |
| `stk_margin`（个股两融余额） | 元 | ×1 |
| `stk_margin_mkt_d` / `stk_margin_mkt_m` / `stk_margin_coll`（市场/担保市值） | 亿元 | ×1e8 |
| `stk_top_list` / `stk_top_inst` / `stk_hm_detail` / `stk_block_trade` | 元 | ×1 |
| `cb_daily.amount` / `cb_call.call_amount` | 万元 | ×10000 |
| `idx_daily_info.amount` / `idx_tdx_classify` 市值 | 亿元 | ×1e8 |
| `idx_tdx_daily.amount` / `idx_ci_daily.amount` | 万元 | ×10000 |
| `stk_daily_basic` / `stk_factor_pro` 市值（total_mv/circ_mv） | 万元 | ×10000 |
| `etf_share_size.total_size` | **万元**（不是亿元） | ×10000 |
| `macro_cn_gdp` / `macro_cn_m` / `macro_sf_month.inc_*` | 亿元 | ×1e8 |
| `macro_sf_month.stk_endval` | 万亿元 | ×1e12 |

**静默读错高发点**：
- 板块资金流三套单位（元/万元/亿元）极易混用；跨表汇总前必须先统一到元。
- 集合竞价 `stk_auction_open/close`：`vol` 是**股**、`amount` 是**元**，与日线（手/千元）不同。
- `idx_ci_daily.vol` 是**万股**；`idx_daily_info.vol` 是**亿股**、`amount` 是**亿元**。
- 百分比类（`fin_indicator`、`pct_chg` 日线）是**百分值**（12.5=12.5%）；周/月线 `pct_chg` 与 `industry_congestion` 是**原始小数/比值**（0~1），×100 才是 %。
- `comments.yaml` 未覆盖的表（如 `stk_moneyflow_mkt_dc`、`stk_ggt_daily`、`idx_sz_daily_info`、`idx_sw_daily` 等）单位未登记，`needs_review` 列引用前必须核实，**不要默认**。

---

## R10. 停更与发布节奏：落后超 SLA 不一定是故障

先排除以下**结构性节奏**，再下"停更/同步失败"结论：

| 表 | 节奏 | 正确解读 |
|---|---|---|
| `macro_slb_len` | 上游停更于 2025-07-25，转 seed | 水位永久停在 2025-07-25，**不是同步失败**，不再日更 |
| `fin_disclosure_date` | 季度性批量发布（SLA 90） | 非日更，按季度披露计划更新 |
| `idx_weight` | 股票指数权重仅**月末**发布；CSI H 系日频 | 取最新月末快照，月中无新权重属正常 |
| `stk_weekly` / `stk_monthly` | 仅周末/月末交易日有数据 | 平日/月中为空属正常 |
| `macro_lpr` | 每月 20 日发布 | 平日为空属正常（SLA 放宽到 35 天） |
| `stk_margin_mkt_m` / `stk_broker_recommend` | 月度（YYYYMM），次月/月初发布 | 无日期列，按月键查询 |
| `macro_cn_gdp` | 季度 | 按 quarter 键 |
| `macro_cn_cpi/ppi/m/sf_month/pmi` | 月度 | 按 month 键 |
| `fin_audit` / `fin_mainbz` / `stk_rewards` / `cb_rating` / `cb_top10_holders` / `idx_ths_member` / `stk_cyq_chips` | ts_code 驱动，周日影子表刷新 | 不进日更，水位按周刷新属正常 |
| `dim_etf_index_map` | seed 维护，引擎不采集 | 由仓库脚本更新，非日更 |

判定停更前：先查 `trade_calendar` 应有交易日，再对照本表节奏；确属故障才查 `table_sync_state` 引用错误原文。
