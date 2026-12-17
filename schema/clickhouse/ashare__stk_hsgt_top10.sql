CREATE TABLE ashare.stk_hsgt_top10
(
    `trade_date` Date,
    `ts_code` String,
    `name` String,
    `close` Float64,
    `change` Float64,
    `rank` Int64,
    `market_type` Int64,
    `amount` Float64,
    `net_amount` String,
    `buy` String,
    `sell` String
)
ENGINE = MergeTree
PARTITION BY toYYYYMM(`trade_date`)
ORDER BY (trade_date,ts_code,market_type,rank)
SETTINGS index_granularity = 8192
