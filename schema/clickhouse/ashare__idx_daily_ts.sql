CREATE TABLE ashare.idx_daily_ts
(
    `ts_code` String,
    `trade_date` Date,
    `close` Nullable(Float64),
    `open` Nullable(Float64),
    `high` Nullable(Float64),
    `low` Nullable(Float64),
    `pre_close` Nullable(Float64),
    `change` Nullable(Float64),
    `pct_chg` Nullable(Float64),
    `vol` Nullable(Float64),
    `amount` Nullable(Float64)
)
ENGINE = MergeTree
PARTITION BY toYYYYMM(trade_date)
ORDER BY (ts_code,trade_date)
SETTINGS index_granularity = 8192
