CREATE TABLE ashare.fund_portfolio
(
    `ts_code` String,
    `ann_date` String,
    `end_date` Date,
    `symbol` String,
    `mkv` Float64,
    `amount` Float64,
    `stk_mkv_ratio` Nullable(Float64),
    `stk_float_ratio` Nullable(Float64)
)
ENGINE = MergeTree
PARTITION BY toYYYYMM(`end_date`)
ORDER BY (ts_code,end_date,symbol)
SETTINGS index_granularity = 8192
