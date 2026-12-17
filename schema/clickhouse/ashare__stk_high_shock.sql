CREATE TABLE ashare.stk_high_shock
(
    `ts_code` String,
    `trade_date` Date,
    `name` String,
    `trade_market` String,
    `reason` String,
    `period` String
)
ENGINE = MergeTree
PARTITION BY toYYYYMM(`trade_date`)
ORDER BY (ts_code,trade_date,reason)
SETTINGS index_granularity = 8192
