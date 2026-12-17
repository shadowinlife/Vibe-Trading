# ClickHouse A 股数据目录（ashare）

> 自动生成，请勿手改。来源：`schema/clickhouse/metadata.json` + `catalog/catalog.yaml`。
> 快照日期 2026-12-16 · 139 张表 · 2401 列（有注释 1380）
> 其中 1 张表落后于各自的 SLA，已在表中标「⚠ 停更」。

## 选表速查

| 你要查什么 | 用哪张表 |
|---|---|
| 个股日行情 / 估值 / 复权价 / 技术指标 | `stk_factor_pro` |
| 每日估值（PE/PB/PS/股息率/换手/市值） | `stk_daily_basic` |
| 复权因子 | `stk_adj_factor`（基金用 `fund_adj`） |
| 周线 / 月线 | `stk_weekly` / `stk_monthly`（pct_chg 是原始小数，×100 得 %） |
| ETF / LOF 日行情 | `fund_daily`；净值 `fund_nav`、持仓 `fund_portfolio` |
| 指数日行情 / 技术指标 | `idx_factor_pro` |
| 指数估值（PE/PB） | `idx_dailybasic`（固定 15 指数宇宙，先读 RULES R3） |
| 指数成分与权重 | `idx_weight`（index_code 驱动，股票指数权重仅月末发布） |
| 板块行情（BK 代码） | `idx_daily_dc` / `idx_quote_dc` |
| 个股资金流（东财/同花顺） | `stk_moneyflow_dc` / `stk_moneyflow_ths`（金额万元） |
| 板块资金流 | `stk_moneyflow_ind_dc`（元）/ `stk_moneyflow_ind_ths` / `stk_moneyflow_cnt_ths`（亿元） |
| 北向/南向资金 | `stk_moneyflow_hsgt`（百万元，2024-08-19 起成交额语义） |
| 两融 | `stk_margin`（个股，元）/ `stk_margin_mkt_d`（市场，亿元） |
| 龙虎榜 / 打板连板 | `stk_top_list` / `stk_limit_list_ths` / `stk_limit_step` |
| 可转债 | `cb_daily`（行情）/ `cb_basic`（条款） |
| 宏观利率 | `macro_shibor` / `macro_lpr`（LPR 每月 20 日发布） |
| 个股基础信息 / 代码解析 | `stk_info`；指数用 `idx_info` |
| ETF→跟踪指数 | `dim_etf_index_map` / `etf_index` |
| 交易日历 / 应有最新交易日 | `trade_calendar` |
| 同步失败 / 是否脱管 | `table_sync_state` |

> 取数前若涉及 ETF↔指数、估值降级、空结果、范围过大，**必须先读 [RULES.md](RULES.md)**。

## market — 行情与估值（日线/周月线/每日指标/复权因子/集合竞价/九转）

| 表 | 粒度 | 水位 | 状态 | 用途 | 行数 |
|---|---|---|---|---|---:|
| [`stk_adj_factor`](tables/stk_adj_factor.md) | 标的-交易日 | 2026-12-16 | ok | 复权因子（前/后复权计算必需），后复权价 = 不复权价 × adj_factor | 15,025,020 |
| [`stk_auction_close`](tables/stk_auction_close.md) | 标的-交易日 | 2026-12-16 | ok | 收盘集合竞价（15:00 竞价 OHLC + vwap） | 15,409,207 |
| [`stk_auction_open`](tables/stk_auction_open.md) | 标的-交易日 | 2026-12-16 | ok | 开盘集合竞价（竞价 OHLC + vwap） | 14,976,266 |
| [`stk_bak_daily`](tables/stk_bak_daily.md) | 标的-交易日 | 2026-12-16 | ok | 备用行情（daily 补充口径，含换手率/量比/活跃度等） | 8,274,203 |
| [`stk_daily`](tables/stk_daily.md) | 标的-交易日 | 2026-12-16 | ok | A 股日线（未复权 OHLCV），轻量行情查询；估值/复权/技术指标用 stk_factor_pro | 14,717,717 |
| [`stk_daily_basic`](tables/stk_daily_basic.md) | 标的-交易日 | 2026-12-16 | ok | 每日估值指标核心（pe/pe_ttm/pb/ps/ps_ttm/股息率/换手/市值），估值筛选首选 | 14,626,944 |
| [`stk_factor_pro`](tables/stk_factor_pro.md) | 标的-交易日 | 2026-12-16 | ok | 个股日行情 + 估值（pe/pe_ttm/pb/ps/dv_ratio）+ 复权价 + 200+ 技术指标的首选表 | 18,823,634 |
| [`stk_monthly`](tables/stk_monthly.md) | 标的-月（月末交易日） | 2026-11-30 | ok | 月线行情，仅月末交易日有数据 | 738,349 |
| [`stk_nineturn`](tables/stk_nineturn.md) | 标的-交易日-频率 | 2026-12-16 | ok | 神奇九转指标（nine_up_turn=+9 上九转 / nine_down_turn=-9 下九转） | 14,120,905 |
| [`stk_weekly`](tables/stk_weekly.md) | 标的-周（周末交易日） | 2026-12-11 | ok | 周线行情，仅周末交易日有数据，平日为空属正常 | 3,128,015 |

## moneyflow — 资金流（个股/板块/大盘/沪深港通十大成交）

| 表 | 粒度 | 水位 | 状态 | 用途 | 行数 |
|---|---|---|---|---|---:|
| [`stk_ggt_daily`](tables/stk_ggt_daily.md) | 交易日 | 2026-12-15 | ok | 港股通每日成交统计（南向资金日度汇总） | 1,594 |
| [`stk_ggt_top10`](tables/stk_ggt_top10.md) | 交易日-标的-市场-排名 | 2026-12-16 | ok | 港股通十大成交股（南向活跃股） | 46,020 |
| [`stk_hsgt_top10`](tables/stk_hsgt_top10.md) | 交易日-标的-市场-排名 | 2026-12-16 | ok | 沪深股通十大成交股（北向活跃股） | 51,390 |
| [`stk_moneyflow`](tables/stk_moneyflow.md) | 标的-交易日 | 2026-12-16 | ok | 个股大中小单资金净流向（主力/超大单/大单/中单/小单，东财口径） | 14,955,853 |
| [`stk_moneyflow_cnt_ths`](tables/stk_moneyflow_cnt_ths.md) | 概念板块-交易日 | 2026-12-16 | ok | 概念板块资金流向（同花顺口径，ts_code 为概念板块代码） | 183,648 |
| [`stk_moneyflow_dc`](tables/stk_moneyflow_dc.md) | 标的-交易日 | 2026-12-16 | ok | 个股资金流向（东财口径，超大/大/中/小单） | 4,199,282 |
| [`stk_moneyflow_hsgt`](tables/stk_moneyflow_hsgt.md) | 交易日 | 2026-12-16 | ok | 沪深港通资金（北向/南向） | 2,375 |
| [`stk_moneyflow_ind_dc`](tables/stk_moneyflow_ind_dc.md) | 板块-交易日-类型 | 2026-12-16 | ok | 板块资金流向（东财口径，content_type 区分行业/概念/地域） | 411,200 |
| [`stk_moneyflow_ind_ths`](tables/stk_moneyflow_ind_ths.md) | 行业板块-交易日 | 2026-12-16 | ok | 行业资金流向（同花顺口径，ts_code 为行业板块代码） | 42,570 |
| [`stk_moneyflow_mkt_dc`](tables/stk_moneyflow_mkt_dc.md) | 交易日 | 2026-12-16 | ok | 大盘资金流向（东财，全市场主力/超大/大/中/小单净额） | 539 |
| [`stk_moneyflow_ths`](tables/stk_moneyflow_ths.md) | 标的-交易日 | 2026-12-16 | ok | 同花顺口径个股资金流向，与 stk_moneyflow（东财口径）互为交叉验证 | 2,436,604 |

## margin — 两融（融资融券明细/统计/标的/担保券）

| 表 | 粒度 | 水位 | 状态 | 用途 | 行数 |
|---|---|---|---|---|---:|
| [`stk_margin`](tables/stk_margin.md) | 标的-交易日 | 2026-12-15 | ok | 个股融资融券明细（融资余额、融券余量、偿还量），判断杠杆资金方向 | 7,094,083 |
| [`stk_margin_coll`](tables/stk_margin_coll.md) | 交易日-标的-序号 | 2026-12-15 | ok | 两融担保券统计（逐券担保数量/市值/折算率） | 8,293,334 |
| [`stk_margin_mkt_d`](tables/stk_margin_mkt_d.md) | 交易日 | 2026-12-15 | ok | 两融市场每日统计（全市场余额/参与投资者数） | 1,685 |
| [`stk_margin_mkt_m`](tables/stk_margin_mkt_m.md) | 月（YYYYMM） | — | 快照 | 两融市场月度统计，次月上旬发布 | 143 |
| [`stk_margin_secs`](tables/stk_margin_secs.md) | 交易日-标的 | 2026-12-16 | ok | 融资融券标的清单（盘前），判断标的是否具备两融资格 | 6,113,541 |
| [`stk_margin_sum`](tables/stk_margin_sum.md) | 交易日-交易所 | 2026-12-15 | ok | 两融交易汇总（按交易所） | 9,048 |

## board — 龙虎榜与打板（龙虎榜/涨跌停榜单/连板/开盘啦/游资/券商金股）

| 表 | 粒度 | 水位 | 状态 | 用途 | 行数 |
|---|---|---|---|---|---:|
| [`stk_broker_recommend`](tables/stk_broker_recommend.md) | 月-券商-标的 | — | 快照 | 券商月度金股 | 16,750 |
| [`stk_hm_detail`](tables/stk_hm_detail.md) | 交易日-标的-游资 | 2026-12-16 | ok | 游资每日交易明细，与 stk_hm_list 名录互补 | 2,875 |
| [`stk_hm_list`](tables/stk_hm_list.md) | 全量快照 | — | 快照 | 游资（热钱）名录，pk 为游资名称 | 121 |
| [`stk_kpl_concept`](tables/stk_kpl_concept.md) | 交易日-题材 | 2026-12-16 | ok | 开盘啦题材成分，与 stk_kpl_list 榜单互补 | 99,739 |
| [`stk_kpl_list`](tables/stk_kpl_list.md) | 交易日-标的 | 2026-12-16 | ok | 开盘啦榜单（题材/人气榜，含涨停/炸板/最后封板时间等） | 149,848 |
| [`stk_limit`](tables/stk_limit.md) | 标的-交易日 | 2026-12-16 | ok | 每日涨停价/跌停价，用于判断封板、连板与可成交性 | 18,466,454 |
| [`stk_limit_cpt_list`](tables/stk_limit_cpt_list.md) | 交易日-板块 | 2026-12-16 | ok | 涨停最强板块统计（ts_code 为板块代码） | 9,628 |
| [`stk_limit_list_d`](tables/stk_limit_list_d.md) | 标的-交易日 | 2026-12-16 | ok | 涨跌停名单（东财，涨停/跌停/炸板），做情绪与连板统计 | 98,128 |
| [`stk_limit_list_ths`](tables/stk_limit_list_ths.md) | 交易日-标的-类型 | 2026-12-16 | ok | 涨跌停榜单（同花顺，limit_type 区分涨停/跌停/炸板） | 56,986 |
| [`stk_limit_step`](tables/stk_limit_step.md) | 交易日-标的 | 2026-12-16 | ok | 涨停连板天梯（nums = 连板数） | 14,274 |
| [`stk_top_inst`](tables/stk_top_inst.md) | 标的-交易日-席位 | 2026-12-16 | ok | 龙虎榜买卖席位（营业部/机构专用），每边仅披露前 5 名 | 1,824,051 |
| [`stk_top_list`](tables/stk_top_list.md) | 标的-交易日 | 2026-12-16 | ok | 龙虎榜上榜个股与上榜原因、买卖额 | 205,627 |

## sector — 板块概念（同花顺/通达信/东财/申万/中信行业）

| 表 | 粒度 | 水位 | 状态 | 用途 | 行数 |
|---|---|---|---|---|---:|
| [`idx_ci_daily`](tables/idx_ci_daily.md) | 行业-交易日 | 2026-12-16 | ok | 中信行业指数日行情 | 740,828 |
| [`idx_dc_concept`](tables/idx_dc_concept.md) | 概念-交易日 | 2026-12-16 | ok | 东财概念板块分类/热度，成分走 idx_member_daily | 87,107 |
| [`idx_member_daily`](tables/idx_member_daily.md) | 交易日-板块-成分股 | 2026-12-16 | ok | 东财板块成分股每日快照（dc_member，3524 万行），回溯历史成分 | 35,240,724 |
| [`idx_sw_classify`](tables/idx_sw_classify.md) | 行业层级字典 | — | 快照 | 申万行业分类字典（SW2014+SW2021，L1/L2/L3 层级与代码，seed 一次性写入） | 870 |
| [`idx_sw_daily`](tables/idx_sw_daily.md) | 行业-交易日 | 2026-12-16 | ok | 申万行业日线（点位/成交额/pe/pb/市值） | 2,403,546 |
| [`idx_sw_member_all`](tables/idx_sw_member_all.md) | 行业-成分股快照 | — | 快照 | 申万行业成分股全量快照（l1/l2/l3_code + in_date/out_date/is_new），行业→个股展开入口 | 5,917 |
| [`idx_tdx_classify`](tables/idx_tdx_classify.md) | 板块-交易日 | 2026-12-16 | ok | 通达信板块分类日快照（含板块股本/市值），20260601 起有数据 | 82,797 |
| [`idx_tdx_daily`](tables/idx_tdx_daily.md) | 板块-交易日 | 2026-12-16 | ok | 通达信板块行情（2026 年新接口，20260601 起有数据） | 83,791 |
| [`idx_tdx_member`](tables/idx_tdx_member.md) | 板块-成分股-交易日 | 2026-12-16 | ok | 通达信板块成分日快照（单页 3000 需分页） | 13,571,051 |
| [`idx_ths_classify`](tables/idx_ths_classify.md) | 全量快照 | — | 快照 | 同花顺板块分类快照（概念/行业/地域/风格，约 2517 条），ts_code 形如 885556.TI | 2,517 |
| [`idx_ths_daily`](tables/idx_ths_daily.md) | 板块-交易日 | 2026-12-16 | ok | 同花顺概念板块行情（点位/成交额） | 2,886,031 |
| [`idx_ths_member`](tables/idx_ths_member.md) | 板块-成分股快照 | — | 快照 | 同花顺板块成分（ts_code 驱动，universe=idx_ths_classify，周日影子刷新） | 352,960 |

## index — 指数（指数行情/权重/国际指数/市场统计/公告）

| 表 | 粒度 | 水位 | 状态 | 用途 | 行数 |
|---|---|---|---|---|---:|
| [`idx_anns`](tables/idx_anns.md) | 公告日-标题 | 2026-12-11 | ok | 指数公司公告（文本） | 336 |
| [`idx_daily_dc`](tables/idx_daily_dc.md) | 标的-交易日 | 2026-12-16 | ok | 东方财富板块指数日行情（概念/行业/地域板块，BK 代码） | 1,765,992 |
| [`idx_daily_info`](tables/idx_daily_info.md) | 交易日-交易所 | 2026-12-16 | ok | 沪深市场每日交易统计（按交易所，daily_info） | 25,943 |
| [`idx_daily_ts`](tables/idx_daily_ts.md) | 标的-交易日 | 2026-12-16 | ok | 指数日线（Tushare index_daily，3261 万行） | 32,612,238 |
| [`idx_dailybasic`](tables/idx_dailybasic.md) | 标的-交易日 | 2026-12-16 | ok | 指数估值（pe/pe_ttm/pb/换手率），固定 15 个指数宇宙 | 57,409 |
| [`idx_factor_pro`](tables/idx_factor_pro.md) | 标的-交易日 | 2026-12-16 | ok | 指数日行情 + 80+ 技术指标（89 列，含 000300.SH / 000688.SH 等指数代码） | 10,537,122 |
| [`idx_global`](tables/idx_global.md) | 标的-交易日 | 2026-12-16 | ok | 国际主要指数行情（index_global） | 34,322 |
| [`idx_info`](tables/idx_info.md) | 全量快照 | — | 快照 | 指数基础信息（名称、发布机构、基期、成分数），指数代码↔名称解析 | 8,000 |
| [`idx_quote_dc`](tables/idx_quote_dc.md) | 标的-交易日 | 2026-12-16 | ok | 板块行情概览（领涨股、涨跌家数、总市值） | 351,809 |
| [`idx_sz_daily_info`](tables/idx_sz_daily_info.md) | 交易日-市场 | 2026-12-16 | ok | 深圳市场每日交易情况（sz_daily_info） | 23,687 |
| [`idx_weight`](tables/idx_weight.md) | 指数-成分股-交易日 | 2026-12-16 | ok | 指数成分与权重（index_code 驱动），指数→成分股展开 | 110,167,155 |

## finance — 财务报表与披露

| 表 | 粒度 | 水位 | 状态 | 用途 | 行数 |
|---|---|---|---|---|---:|
| [`fin_audit`](tables/fin_audit.md) | 标的-报告期 | 2026-11-02 | ok | 审计意见类型（标准无保留/保留/无法表示等） | 88,767 |
| [`fin_balance`](tables/fin_balance.md) | 标的-报告期 | 2026-11-02 | ok | 资产负债表（158 列） | 279,946 |
| [`fin_cashflow`](tables/fin_cashflow.md) | 标的-报告期 | 2026-11-02 | ok | 现金流量表（经营/投资/筹资） | 278,705 |
| [`fin_disclosure_date`](tables/fin_disclosure_date.md) | 标的-报告期 | 2026-10-30 | ok | 财报预约披露日期与实际披露日期 | 253,738 |
| [`fin_express`](tables/fin_express.md) | 标的-报告期 | 2026-10-21 | ok | 业绩快报（早于正式财报） | 33,478 |
| [`fin_forecast`](tables/fin_forecast.md) | 标的-报告期 | 2026-10-24 | ok | 业绩预告（预增/预减/扭亏类型与幅度） | 121,648 |
| [`fin_income`](tables/fin_income.md) | 标的-报告期 | 2026-11-02 | ok | 利润表（营收、净利润、EPS） | 288,195 |
| [`fin_indicator`](tables/fin_indicator.md) | 标的-报告期 | 2026-11-02 | ok | 财务指标（ROE/ROA/毛利率/资产负债率/每股指标），做筛选最常用 | 310,916 |
| [`fin_mainbz`](tables/fin_mainbz.md) | 标的-报告期-业务 | 2026-06-30 | ok | 主营业务构成（分产品/分地区收入与毛利率） | 822,775 |
| [`fin_report_rc`](tables/fin_report_rc.md) | 标的-研报日-机构-季度 | 2026-12-16 | ok | 券商盈利预测（研报口径，report_date 维度） | 2,012,504 |
| [`fin_top10_float_holders`](tables/fin_top10_float_holders.md) | 标的-报告期-股东 | 2026-10-31 | ok | 前十大流通股东持股 | 2,171,204 |
| [`fin_top10_holders`](tables/fin_top10_holders.md) | 标的-报告期-股东 | 2026-10-31 | ok | 前十大股东持股 | 1,574,056 |

## holder — 股东与股权（户数/增减持/质押/回购/解禁/分红/增发/薪酬/调研/异常波动）

| 表 | 粒度 | 水位 | 状态 | 用途 | 行数 |
|---|---|---|---|---|---:|
| [`stk_alert`](tables/stk_alert.md) | 标的-提示期-类型 | 2026-12-16 | ok | 交易所重点提示证券（start_date 维度） | 374 |
| [`stk_dividend`](tables/stk_dividend.md) | 标的-除权除息日 | 2026-12-05 | ok | 分红送股方案与除权除息日，复权因子校验的辅助表 | 118,938 |
| [`stk_high_shock`](tables/stk_high_shock.md) | 标的-交易日-原因 | 2026-12-15 | ok | 个股严重异常波动（2026-12 新接口，稀疏事件） | 10 |
| [`stk_holdernumber`](tables/stk_holdernumber.md) | 标的-公告期 | 2026-12-16 | ok | 股东户数与户均持股，判断筹码集中度变化 | 465,915 |
| [`stk_holdertrade`](tables/stk_holdertrade.md) | 标的-公告-股东 | 2026-12-16 | ok | 股东/高管增减持（方向、股数、均价、占比） | 319,063 |
| [`stk_managers`](tables/stk_managers.md) | 标的-任职期 | 2026-12-15 | ok | 董监高人员名录与任职（性别/学历/职务/任期） | 461,233 |
| [`stk_pledge_detail`](tables/stk_pledge_detail.md) | 标的-公告-质押笔 | 2026-12-16 | ok | 股权质押逐笔明细（质押方、质权方、数量） | 209,321 |
| [`stk_pledge_stat`](tables/stk_pledge_stat.md) | 标的-统计期 | 2026-12-11 | ok | 股权质押比例与质押次数（中登周频） | 1,661,641 |
| [`stk_repurchase`](tables/stk_repurchase.md) | 标的-公告 | 2026-12-16 | ok | 股份回购进度（预案/实施/完成）与回购数量金额 | 53,000 |
| [`stk_rewards`](tables/stk_rewards.md) | 标的-公告-激励对象 | 2026-12-09 | ok | 管理层薪酬与持股（reward 薪酬、hold_vol 持股） | 1,510,217 |
| [`stk_seasoned`](tables/stk_seasoned.md) | 标的-公告 | 2026-12-15 | ok | 股票增发（69 列宽表） | 1,159 |
| [`stk_share_float`](tables/stk_share_float.md) | 标的-解禁日 | 2026-12-16 | ok | 限售股解禁（解禁数量、占比、股东类型），判断供给冲击 | 429,527 |
| [`stk_shock`](tables/stk_shock.md) | 标的-交易日-原因 | 2026-12-16 | ok | 个股异常波动（2026 年新接口，20260601 起有数据） | 3,124 |
| [`stk_surv`](tables/stk_surv.md) | 标的-调研活动 | — | 快照 | 机构调研记录（参与机构、调研日期、接待人员/方式） | 293,590 |

## fund — 基金与 ETF

| 表 | 粒度 | 水位 | 状态 | 用途 | 行数 |
|---|---|---|---|---|---:|
| [`dim_etf_index_map`](tables/dim_etf_index_map.md) | ETF-指数映射 | — | 快照 | ETF→跟踪指数映射（seed：9 条已核验 + benchmark 文本匹配），ETF↔指数换算第一站 | 838 |
| [`etf_basic`](tables/etf_basic.md) | 全量快照 | — | 快照 | ETF 基本信息全量快照 | 2,464 |
| [`etf_index`](tables/etf_index.md) | 全量快照 | — | 快照 | ETF 跟踪指数全量快照（上游官方口径），与 dim_etf_index_map 互补 | 622 |
| [`etf_share_size`](tables/etf_share_size.md) | 交易日-标的 | 2026-12-15 | ok | ETF 份额规模（日度） | 1,500,449 |
| [`fund_adj`](tables/fund_adj.md) | 标的-交易日 | 2026-12-16 | ok | 基金/ETF 复权因子 | 2,254,991 |
| [`fund_benchmark`](tables/fund_benchmark.md) | 全量快照 | — | 快照 | 基金业绩基准全量快照（mkt_idx_bmk） | 141 |
| [`fund_company`](tables/fund_company.md) | 全量快照 | — | 快照 | 基金管理人全量快照（接口无 ts_code 列，name 唯一） | 215 |
| [`fund_daily`](tables/fund_daily.md) | 标的-交易日 | 2026-12-16 | ok | ETF/LOF 日行情，ETF 价格的唯一权威表 | 3,323,175 |
| [`fund_div`](tables/fund_div.md) | 标的-公告-分红进程 | 2026-12-16 | ok | 基金分红 | 6,796 |
| [`fund_info`](tables/fund_info.md) | 全量快照 | — | 快照 | 公募基金基础信息（fund_basic market=E 全量快照，名称/管理人/类型/基准） | 3,066 |
| [`fund_manager`](tables/fund_manager.md) | 全量快照 | — | 快照 | 基金经理全量快照（>5000 行需分页） | 5,000 |
| [`fund_nav`](tables/fund_nav.md) | 标的-净值日 | 2026-12-16 | ok | 公募基金净值（nav_date 维度，含单位/累计/复权净值） | 29,648,467 |
| [`fund_portfolio`](tables/fund_portfolio.md) | 标的-报告期-持仓标的 | 2026-09-30 | ok | 基金持仓（报告期维度，单页 8000 需分页） | 14,417,894 |
| [`fund_share`](tables/fund_share.md) | 标的-交易日 | 2026-12-15 | ok | 基金份额规模（交易所基金日度） | 1,657,737 |

## cb — 可转债

| 表 | 粒度 | 水位 | 状态 | 用途 | 行数 |
|---|---|---|---|---|---:|
| [`cb_basic`](tables/cb_basic.md) | 全量快照 | — | 快照 | 可转债基础信息快照（票息/转股价条款），cb_rating/cb_top10_holders 的 universe | 1,183 |
| [`cb_call`](tables/cb_call.md) | 标的-公告 | 2026-12-16 | ok | 可转债赎回信息 | 500 |
| [`cb_daily`](tables/cb_daily.md) | 标的-交易日 | 2026-12-16 | ok | 可转债日线行情 | 708,378 |
| [`cb_issue`](tables/cb_issue.md) | 标的-公告 | 2026-12-17 | ok | 可转债发行 | 76 |
| [`cb_rating`](tables/cb_rating.md) | 标的-公告-评级机构 | 2026-12-16 | ok | 可转债评级（ts_code 驱动，universe=cb_basic，周日影子刷新） | 5,069 |
| [`cb_share`](tables/cb_share.md) | 标的-公告-报告期 | 2026-12-16 | ok | 可转债转股结果 | 8,813 |
| [`cb_top10_holders`](tables/cb_top10_holders.md) | 标的-报告期-持有人 | 2026-06-30 | ok | 可转债十大持有人（ts_code 驱动，universe=cb_basic，报告期维度） | 34,810 |

## macro — 宏观（利率/月度统计）

| 表 | 粒度 | 水位 | 状态 | 用途 | 行数 |
|---|---|---|---|---|---:|
| [`macro_cn_cpi`](tables/macro_cn_cpi.md) | 月 | — | 快照 | CPI 月度数据（价格指数，同比口径） | 515 |
| [`macro_cn_gdp`](tables/macro_cn_gdp.md) | 季度 | — | 快照 | GDP 季度数据（全量快照） | 179 |
| [`macro_cn_m`](tables/macro_cn_m.md) | 月 | — | 快照 | 货币供应量月度（M0/M1/M2） | 587 |
| [`macro_cn_pmi`](tables/macro_cn_pmi.md) | 月 | — | 快照 | PMI 月度（59 列） | 263 |
| [`macro_cn_ppi`](tables/macro_cn_ppi.md) | 月 | — | 快照 | PPI 月度数据（价格指数，同比口径） | 422 |
| [`macro_hibor`](tables/macro_hibor.md) | 日期 | 2026-12-16 | ok | Hibor 利率（date 维度） | 1,633 |
| [`macro_lpr`](tables/macro_lpr.md) | 日期 | 2026-11-20 | ok | LPR 贷款基础利率（每月 20 日发布，平日为空属正常） | 1,458 |
| [`macro_sf_month`](tables/macro_sf_month.md) | 月 | — | 快照 | 社融增量月度 | 299 |
| [`macro_shibor`](tables/macro_shibor.md) | 日期 | 2026-12-16 | ok | Shibor 利率（date 维度） | 4,117 |
| [`macro_shibor_quote`](tables/macro_shibor_quote.md) | 日期-报价行 | 2026-12-16 | ok | Shibor 报价行明细（date+bank） | 30,073 |
| [`macro_slb_len`](tables/macro_slb_len.md) | 交易日 | 2025-07-25 | ⚠ 停更 | 转融资交易汇总（历史数据，已停更转 seed） | 2,811 |
| [`macro_wz_index`](tables/macro_wz_index.md) | 日期 | 2026-12-15 | ok | 温州民间借贷利率（date 维度） | 1,497 |

## basic — 标的基础信息（股票/交易日历/ST/停复牌）

| 表 | 粒度 | 水位 | 状态 | 用途 | 行数 |
|---|---|---|---|---|---:|
| [`stk_bse_mapping`](tables/stk_bse_mapping.md) | 全量快照 | — | 快照 | 北交所旧代码与新代码映射；查询北交所历史代码前先过这张表 | 248 |
| [`stk_company`](tables/stk_company.md) | 全量快照 | — | 快照 | 公司概况（注册地、上市日期、主营业务、法人） | 6,370 |
| [`stk_info`](tables/stk_info.md) | 全量快照 | — | 快照 | A 股股票基础信息（名称、行业、上市状态、实控人），代码↔名称解析的第一站 | 5,582 |
| [`stk_name_history`](tables/stk_name_history.md) | 标的-报告期 | 2026-12-14 | ok | 股票曾用名与变更原因，做名称模糊匹配前先确认不是旧名 | 10,000 |
| [`stk_new_share`](tables/stk_new_share.md) | 标的-发行 | — | 快照 | 新股发行信息（发行价、发行量、上市日） | 4,356 |
| [`stk_st_daily`](tables/stk_st_daily.md) | 标的-交易日 | 2026-12-16 | ok | ST / *ST / 退市风险状态日历，做可交易池过滤 | 507,380 |
| [`stk_suspend`](tables/stk_suspend.md) | 标的-交易日 | 2026-12-16 | ok | 停复牌日历；回测遇停牌应跳过而不是按前收盘成交 | 642,037 |
| [`trade_calendar`](tables/trade_calendar.md) | 全量快照 | — | 快照 | 交易日历（2000-2030），判断「最新应有交易日」「是否休市」的唯一依据 | 13,527 |

## cross — 跨市场与筹码（A/H比价/沪深股通持股/CCASS/大宗/筹码）

| 表 | 粒度 | 水位 | 状态 | 用途 | 行数 |
|---|---|---|---|---|---:|
| [`stk_ah_comparison`](tables/stk_ah_comparison.md) | 标的-交易日 | 2026-12-16 | ok | A/H 股比价（同一公司的 A 股与 H 股价格、溢价率） | 58,025 |
| [`stk_block_trade`](tables/stk_block_trade.md) | 成交笔-交易日 | 2026-12-16 | ok | 大宗交易逐笔（成交价、成交量、溢价率、买卖营业部） | 524,051 |
| [`stk_ccass_hold`](tables/stk_ccass_hold.md) | 标的-交易日 | 2026-12-15 | ok | 香港中央结算持股（CCASS，港股通托管口径） | 3,409,680 |
| [`stk_cyq_chips`](tables/stk_cyq_chips.md) | 标的-交易日-价格 | 2026-12-11 | ok | 逐价位筹码占比（ts_code 驱动，15 天窗口限窗采集，周日影子刷新） | 5,726,772 |
| [`stk_cyq_perf`](tables/stk_cyq_perf.md) | 标的-交易日 | 2026-12-16 | ok | 筹码分布派生指标（获利比例、平均成本、90/70 成本区间与集中度） | 9,902,144 |
| [`stk_hk_hold`](tables/stk_hk_hold.md) | 标的-交易日 | 2026-12-15 | ok | 沪深股通持股（持股数量、占比） | 6,087,183 |

## ops — 运维元数据（同步状态/漂移日志/行业景气拥挤度）

| 表 | 粒度 | 水位 | 状态 | 用途 | 行数 |
|---|---|---|---|---|---:|
| [`industry_congestion`](tables/industry_congestion.md) | 行业-交易日 | 2026-12-16 | ok | 申万一级行业拥挤度（成交金额占比 + 250 日滚动分位，管道自算） | 108,895 |
| [`industry_prosperity_median`](tables/industry_prosperity_median.md) | 行业-交易日 | 2026-12-16 | ok | 申万一级行业景气度中位数（PIT 成分股最新披露 or_yoy/netprofit_yoy 中位数，管道自算） | 125,519 |
| [`schema_drift_log`](tables/schema_drift_log.md) | 事件 | — | 快照 | 上游字段漂移记录（列增删改），解释「昨天还能查的列今天没了」 | 11,346 |
| [`table_sync_state`](tables/table_sync_state.md) | 表-维度-维度值 | — | 快照 | 同步状态（每表每维度的 is_sync / 行数 / 错误信息），判断「没数据」还是「没同步」 | 336,401 |
