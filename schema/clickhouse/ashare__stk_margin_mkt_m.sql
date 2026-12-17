CREATE TABLE ashare.stk_margin_mkt_m
(
    `month` String,
    `tgt_sec_cnt` String,
    `rzmre` Float64,
    `rq_mre_amt` Float64,
    `rzrq_mre_amt` Float64,
    `rzye` Float64,
    `rqye` Float64,
    `rzrqye` Float64,
    `broker_cnt` String,
    `dept_cnt` String,
    `end_acct_cnt` Float64,
    `new_acct_cnt` Float64,
    `margin_stk_val` Float64,
    `margin_bond_fund` Float64,
    `margin_sec_val` Float64,
    `margin_cash` Float64,
    `margin_other_val` Float64,
    `margin_total_val` Float64,
    `avg_maint_ratio` Float64
)
ENGINE = MergeTree
ORDER BY (month)
SETTINGS index_granularity = 8192
