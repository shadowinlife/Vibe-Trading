CREATE TABLE ashare.stk_moneyflow_mkt_dc
(
    `trade_date` Date,
    `close_sh` Float64,
    `pct_change_sh` Float64,
    `close_sz` Float64,
    `pct_change_sz` Float64,
    `net_amount` Float64,
    `net_amount_rate` Float64,
    `buy_elg_amount` Float64,
    `buy_elg_amount_rate` Float64,
    `buy_lg_amount` Float64,
    `buy_lg_amount_rate` Float64,
    `buy_md_amount` Float64,
    `buy_md_amount_rate` Float64,
    `buy_sm_amount` Float64,
    `buy_sm_amount_rate` Float64
)
ENGINE = MergeTree
PARTITION BY toYYYYMM(trade_date)
ORDER BY (trade_date)
SETTINGS index_granularity = 8192
