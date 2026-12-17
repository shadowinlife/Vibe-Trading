CREATE TABLE ashare.stk_margin_sum
(
    `trade_date` Date,
    `exchange_id` String,
    `rzye` Float64,
    `rzmre` Float64,
    `rzche` Float64,
    `rqye` Float64,
    `rqmcl` Float64,
    `rzrqye` Float64,
    `rqyl` Float64
)
ENGINE = MergeTree
PARTITION BY toYYYYMM(trade_date)
ORDER BY (trade_date,exchange_id)
SETTINGS index_granularity = 8192
