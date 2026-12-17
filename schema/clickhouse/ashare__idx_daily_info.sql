CREATE TABLE ashare.idx_daily_info
(
    `trade_date` Date,
    `ts_code` String,
    `ts_name` String,
    `com_count` Int64,
    `total_share` Nullable(Float64),
    `float_share` Nullable(Float64),
    `total_mv` Nullable(Float64),
    `float_mv` Nullable(Float64),
    `amount` Float64,
    `vol` Nullable(Float64),
    `trans_count` String,
    `pe` Nullable(Float64),
    `tr` Nullable(Float64),
    `exchange` String
)
ENGINE = MergeTree
PARTITION BY toYYYYMM(`trade_date`)
ORDER BY (trade_date,ts_code)
SETTINGS index_granularity = 8192
