CREATE TABLE ashare.idx_sw_daily
(
    `ts_code` String,
    `trade_date` Date,
    `name` String,
    `open` Float64,
    `low` Float64,
    `high` Float64,
    `close` Float64,
    `change` Float64,
    `pct_change` Float64,
    `vol` Float64,
    `amount` Float64,
    `pe` Nullable(Float64),
    `pb` Float64,
    `float_mv` Float64,
    `total_mv` Float64
)
ENGINE = MergeTree
PARTITION BY toYYYYMM(trade_date)
ORDER BY (ts_code,trade_date)
SETTINGS index_granularity = 8192
