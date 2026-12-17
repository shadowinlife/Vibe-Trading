CREATE TABLE ashare.fund_share
(
    `ts_code` String,
    `trade_date` Date,
    `fd_share` Float64,
    `fund_type` String,
    `market` String
)
ENGINE = MergeTree
PARTITION BY toYYYYMM(`trade_date`)
ORDER BY (ts_code,trade_date)
SETTINGS index_granularity = 8192
