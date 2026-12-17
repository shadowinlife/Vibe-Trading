CREATE TABLE ashare.stk_moneyflow_ind_dc
(
    `trade_date` Date,
    `content_type` String,
    `ts_code` String,
    `name` String,
    `pct_chg` Float64,
    `close` Float64,
    `net_amount` Float64,
    `net_amount_rate` Float64,
    `buy_elg_amount` Float64,
    `buy_elg_amount_rate` Float64,
    `buy_lg_amount` Float64,
    `buy_lg_amount_rate` Float64,
    `buy_md_amount` Float64,
    `buy_md_amount_rate` Float64,
    `buy_sm_amount` Float64,
    `buy_sm_amount_rate` Float64,
    `buy_sm_amount_stock` String,
    `rank` Int64
)
ENGINE = MergeTree
PARTITION BY toYYYYMM(`trade_date`)
ORDER BY (trade_date,ts_code,content_type)
SETTINGS index_granularity = 8192
