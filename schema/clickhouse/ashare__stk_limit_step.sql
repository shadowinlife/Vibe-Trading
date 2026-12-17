CREATE TABLE ashare.stk_limit_step
(
    `ts_code` String,
    `name` String,
    `trade_date` Date,
    `nums` String
)
ENGINE = MergeTree
PARTITION BY toYYYYMM(`trade_date`)
ORDER BY (trade_date,ts_code)
SETTINGS index_granularity = 8192
