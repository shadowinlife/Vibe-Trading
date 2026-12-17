# stk_seasoned

股票增发（69 列宽表）

| 项 | 值 |
|---|---|
| 领域 | `holder` |
| 资产类别 | `stock` |
| 粒度 | 标的-公告 |
| 主键 | `ts_code`, `ann_date` |
| 日期列 | `ann_date`（Date） |
| 数据水位 | 2026-12-15（落后 1 自然日） |
| 新鲜度 SLA | 14 天 |
| 权威行情表 | 否 |
| 可估值 | 否 |
| 状态 | ok |
| 行数 | 1,159 |
| 列数 | 69 |

## 单位

| 列 | 单位 |
|---|---|
| `fo_price_act` | 元 |
| `fo_raise_total_act` | 元 |
| `fo_vol_act` | 股 |
| `fo_price_ratio` | 百分比 |

## 注意事项

- 增发价格元、数量股、比例百分比；按 ann_date 增量

## 相关表

[`stk_share_float`](stk_share_float.md), [`stk_info`](stk_info.md)

## 列清单（69 列，有注释 69 列）

| # | 列 | 类型 | 注释 |
|---:|---|---|---|
| 1 | `ts_code` | `String` | source=tushare stk_seasoned; desc=股票代码 |
| 2 | `ann_date` | `Date` | source=tushare stk_seasoned; desc=公告日期 |
| 3 | `first_ann_date` | `String` | source=tushare stk_seasoned; desc=首次发布公告日期 |
| 4 | `proj_info_source` | `String` | source=tushare stk_seasoned; desc=信息来源 |
| 5 | `board_approval_dt` | `String` | source=tushare stk_seasoned; desc=董事会审议通过并公告日期 |
| 6 | `sh_approval_dt` | `String` | source=tushare stk_seasoned; desc=股东大会决议公告日期 |
| 7 | `sasac_approval_dt` | `String` | source=tushare stk_seasoned; desc=国资委通过公告日 |
| 8 | `csrc_approval_dt` | `String` | source=tushare stk_seasoned; desc=证监会批准公告日 |
| 9 | `fo_type` | `String` | source=tushare stk_seasoned; desc=增发类别:公开,非公开 |
| 10 | `fo_stock_type` | `String` | source=tushare stk_seasoned; desc=增发A股类型 |
| 11 | `cur_stage` | `String` | source=tushare stk_seasoned; desc=进程:意向,董事会预案,监管审批,实施,终止 |
| 12 | `valid_st_dt` | `String` | source=tushare stk_seasoned; desc=预案有效期起始日期 |
| 13 | `valid_end_dt` | `String` | source=tushare stk_seasoned; desc=预案有效期截止日期 |
| 14 | `plan_chg_type` | `String` | source=tushare stk_seasoned; desc=方案变动类型 方案调整 增发变更 推迟 终止 |
| 15 | `plan_chg_ann_dt` | `String` | source=tushare stk_seasoned; desc=方案变动公告日期 |
| 16 | `pricing_method` | `String` | source=tushare stk_seasoned; desc=定价方式 估值定价 协商定价 市价参考 询价方式投 限价约束 |
| 17 | `pricing_base_dt` | `String` | source=tushare stk_seasoned; desc=定价基准日 |
| 18 | `price_basis` | `String` | source=tushare stk_seasoned; desc=价格制定依据 |
| 19 | `fo_vol_high` | `String` | unit=shares; source=tushare stk_seasoned; desc=预计发行量上限（股） |
| 20 | `fo_vol_low` | `String` | unit=shares; source=tushare stk_seasoned; desc=预计发行量下限（股） |
| 21 | `fo_price_high` | `Nullable(Float64)` | unit=yuan (CNY); source=tushare stk_seasoned; desc=预计发行价上限（元） |
| 22 | `fo_price_low` | `Nullable(Float64)` | unit=yuan (CNY); source=tushare stk_seasoned; desc=预计发行价下限（元） |
| 23 | `fo_price_ratio` | `Float64` | unit=percent (%); source=tushare stk_seasoned; desc=预计价格相对基准价格比例（%） |
| 24 | `fo_raise_total` | `Float64` | unit=yuan (CNY); source=tushare stk_seasoned; desc=预计募集资金总额（元） |
| 25 | `fo_purpose` | `String` | source=tushare stk_seasoned; desc=增发目的 |
| 26 | `fo_investor` | `String` | source=tushare stk_seasoned; desc=预计发行对象 |
| 27 | `sub_method` | `String` | source=tushare stk_seasoned; desc=认购方式 纯现金 资产类 其他 |
| 28 | `fo_price_act` | `String` | unit=yuan (CNY); source=tushare stk_seasoned; desc=发行价（元） |
| 29 | `fo_vol_act` | `String` | unit=shares; source=tushare stk_seasoned; desc=发行量（股） |
| 30 | `fo_raise_total_act` | `String` | unit=yuan (CNY); source=tushare stk_seasoned; desc=募集资金总额（元） |
| 31 | `fo_raise_net_act` | `String` | unit=yuan (CNY); source=tushare stk_seasoned; desc=募集资金净额（元） |
| 32 | `fo_exp_total` | `String` | unit=yuan (CNY); source=tushare stk_seasoned; desc=发行费用总额（元） |
| 33 | `uw_fee` | `String` | unit=yuan (CNY); source=tushare stk_seasoned; desc=承销保荐费（元） |
| 34 | `fo_exp_audit` | `String` | unit=yuan (CNY); source=tushare stk_seasoned; desc=审计费（元） |
| 35 | `fo_exp_legal` | `String` | unit=yuan (CNY); source=tushare stk_seasoned; desc=律师费（元） |
| 36 | `fo_exp_inst` | `String` | unit=yuan (CNY); source=tushare stk_seasoned; desc=中介机构费（元） |
| 37 | `fo_exp_pub` | `String` | unit=yuan (CNY); source=tushare stk_seasoned; desc=上网发行费（元） |
| 38 | `fo_exp_reg` | `String` | unit=yuan (CNY); source=tushare stk_seasoned; desc=股票登记费（元） |
| 39 | `fo_exp_other` | `String` | unit=yuan (CNY); source=tushare stk_seasoned; desc=其他费用（元） |
| 40 | `fo_exp_per_share` | `String` | unit=yuan (CNY); source=tushare stk_seasoned; desc=每股发行费（元） |
| 41 | `issue_obj_type` | `String` | source=tushare stk_seasoned; desc=发行对象类型 全体投资者 大股东及大股东关联方 机构投资者 自然人 |
| 42 | `pe_issue` | `String` | unit=ratio; source=tushare stk_seasoned; desc=增发市盈率（按增发前总股本） |
| 43 | `pub_plac_qty` | `String` | unit=shares; source=tushare stk_seasoned; desc=网上发行股数(股） |
| 44 | `onl_pch_vol` | `String` | unit=shares; source=tushare stk_seasoned; desc=网上发行有效申购数量（股） |
| 45 | `onl_pch_num` | `String` | source=tushare stk_seasoned; desc=网上发行有效申购户数（户） |
| 46 | `onl_pch_excess` | `String` | unit=times; source=tushare stk_seasoned; desc=网上发行超额认购倍数 |
| 47 | `onl_winning_rate` | `String` | unit=percent (%); source=tushare stk_seasoned; desc=网上发行中签率（%） |
| 48 | `inst_plac_qty` | `String` | unit=shares; source=tushare stk_seasoned; desc=专业机构配售股数（股） |
| 49 | `inst_sub_eff_total` | `String` | unit=shares; source=tushare stk_seasoned; desc=专业机构有效申购总量（股） |
| 50 | `inst_sub_eff_cnt` | `String` | source=tushare stk_seasoned; desc=专业机构有效申购户数（户） |
| 51 | `inst_oversub_times` | `String` | unit=times; source=tushare stk_seasoned; desc=专业机构超额认购倍数（倍） |
| 52 | `a_inv_plac_qty` | `String` | unit=shares; source=tushare stk_seasoned; desc=A类投资者配售股数（股） |
| 53 | `b_inv_plac_qty` | `String` | unit=shares; source=tushare stk_seasoned; desc=B类投资者配售股数（股） |
| 54 | `old_sh_pre_plac_qty` | `String` | unit=shares; source=tushare stk_seasoned; desc=老股东优先配售股数（股） |
| 55 | `old_sh_pre_plac_ratio` | `String` | unit=percent (%); source=tushare stk_seasoned; desc=老股东优先配售比例 % |
| 56 | `clw_between_inst_pub` | `String` | unit=shares; source=tushare stk_seasoned; desc=网上网下回拨股数(股) |
| 57 | `prospectus_pub_dt` | `String` | source=tushare stk_seasoned; desc=募集说明书对外披露日期 |
| 58 | `offer_intent_pub_dt` | `String` | source=tushare stk_seasoned; desc=发行意向文件披露日期 |
| 59 | `apply_date` | `String` | source=tushare stk_seasoned; desc=申购日 |
| 60 | `old_sh_pre_plac_dt` | `String` | source=tushare stk_seasoned; desc=老股东优先配售日期 |
| 61 | `onl_issue_date` | `String` | source=tushare stk_seasoned; desc=网上发行日期 |
| 62 | `uw_start_dt` | `String` | source=tushare stk_seasoned; desc=承销期起始日 |
| 63 | `uw_end_dt` | `String` | source=tushare stk_seasoned; desc=承销期截止日 |
| 64 | `uw_mode` | `String` | source=tushare stk_seasoned; desc=承销方式 券商包销 非包销代销 上市公司自销 |
| 65 | `new_share_list_dt` | `String` | source=tushare stk_seasoned; desc=新增股份上市日期 |
| 66 | `list_circ_qty` | `String` | unit=shares; source=tushare stk_seasoned; desc=本次上市流通股数（股） |
| 67 | `right_reg_dt` | `String` | source=tushare stk_seasoned; desc=股权登记日 |
| 68 | `ex_right_dt` | `String` | source=tushare stk_seasoned; desc=除权日 |
| 69 | `update_flag` | `String` | source=tushare stk_seasoned; desc=更新标识 默认为0 有更新时为1 |
