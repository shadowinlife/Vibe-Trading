CREATE TABLE ashare.idx_tdx_classify
(
    `ts_code` String,
    `trade_date` Date,
    `name` String,
    `idx_type` String,
    `idx_count` Int64,
    `total_share` Nullable(Float64),
    `float_share` Nullable(Float64),
    `total_mv` Nullable(Float64),
    `float_mv` Nullable(Float64)
)
ENGINE = MergeTree
PARTITION BY toYYYYMM(`trade_date`)
ORDER BY (ts_code,trade_date)
SETTINGS index_granularity = 8192
