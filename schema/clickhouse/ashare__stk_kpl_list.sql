CREATE TABLE ashare.stk_kpl_list
(
    `ts_code` String,
    `name` String,
    `trade_date` Date,
    `lu_time` String,
    `ld_time` String,
    `open_time` String,
    `last_time` String,
    `lu_desc` String,
    `tag` String,
    `theme` String,
    `net_change` Float64,
    `bid_amount` String,
    `status` String,
    `bid_change` String,
    `bid_turnover` String,
    `lu_bid_vol` String,
    `pct_chg` String,
    `bid_pct_chg` String,
    `rt_pct_chg` String,
    `limit_order` Float64,
    `amount` Float64,
    `turnover_rate` Float64,
    `free_float` Float64,
    `lu_limit_order` Float64
)
ENGINE = MergeTree
PARTITION BY toYYYYMM(trade_date)
ORDER BY (trade_date,ts_code)
SETTINGS index_granularity = 8192
