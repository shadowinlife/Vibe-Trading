CREATE TABLE ashare.idx_sz_daily_info
(
    `trade_date` Date,
    `ts_code` String,
    `count` Int64,
    `amount` Float64,
    `vol` String,
    `total_share` String,
    `total_mv` Nullable(Float64),
    `float_share` String,
    `float_mv` Nullable(Float64)
)
ENGINE = MergeTree
PARTITION BY toYYYYMM(`trade_date`)
ORDER BY (trade_date,ts_code)
SETTINGS index_granularity = 8192
