CREATE TABLE ashare.stk_bak_daily
(
    `ts_code` String,
    `trade_date` Date,
    `name` String,
    `pct_chg` Float64,
    `close` Float64,
    `change` Float64,
    `open` Float64,
    `high` Float64,
    `low` Float64,
    `pre_close` Float64,
    `vol_ratio` Float64,
    `turn_over` Float64,
    `swing` Float64,
    `vol` Float64,
    `amount` Float64,
    `selling` Float64,
    `buying` Float64,
    `total_share` Float64,
    `float_share` Float64,
    `pe` Float64,
    `industry` String,
    `area` String,
    `float_mv` Float64,
    `total_mv` Float64,
    `avg_price` Float64,
    `strength` Float64,
    `activity` Float64,
    `avg_turnover` Float64,
    `attack` Float64,
    `interval_3` String,
    `interval_6` String
)
ENGINE = MergeTree
PARTITION BY toYYYYMM(`trade_date`)
ORDER BY (ts_code,trade_date)
SETTINGS index_granularity = 8192
