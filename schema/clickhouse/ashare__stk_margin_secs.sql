CREATE TABLE ashare.stk_margin_secs
(
    `trade_date` Date,
    `ts_code` String,
    `name` String,
    `exchange` String
)
ENGINE = MergeTree
PARTITION BY toYYYYMM(`trade_date`)
ORDER BY (trade_date,ts_code)
SETTINGS index_granularity = 8192
