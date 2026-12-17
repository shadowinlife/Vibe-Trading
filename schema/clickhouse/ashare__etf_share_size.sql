CREATE TABLE ashare.etf_share_size
(
    `trade_date` Date,
    `ts_code` String,
    `etf_name` String,
    `total_share` Float64,
    `total_size` Nullable(Float64),
    `exchange` String
)
ENGINE = MergeTree
PARTITION BY toYYYYMM(`trade_date`)
ORDER BY (trade_date,ts_code)
SETTINGS index_granularity = 8192
