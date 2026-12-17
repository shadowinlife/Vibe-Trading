CREATE TABLE ashare.idx_global
(
    `ts_code` String,
    `trade_date` Date,
    `open` Nullable(Float64),
    `close` Float64,
    `high` Nullable(Float64),
    `low` Nullable(Float64),
    `pre_close` Float64,
    `change` Float64,
    `pct_chg` Float64,
    `swing` Nullable(Float64),
    `vol` Nullable(Float64)
)
ENGINE = MergeTree
PARTITION BY toYYYYMM(`trade_date`)
ORDER BY (ts_code,trade_date)
SETTINGS index_granularity = 8192
