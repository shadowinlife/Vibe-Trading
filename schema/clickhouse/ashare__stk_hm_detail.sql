CREATE TABLE ashare.stk_hm_detail
(
    `trade_date` Date,
    `ts_code` String,
    `ts_name` String,
    `buy_amount` Float64,
    `sell_amount` Float64,
    `net_amount` Float64,
    `hm_name` String,
    `hm_orgs` String
)
ENGINE = MergeTree
PARTITION BY toYYYYMM(`trade_date`)
ORDER BY (trade_date,ts_code,hm_name)
SETTINGS index_granularity = 8192
