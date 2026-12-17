CREATE TABLE ashare.stk_daily_basic
(
    `ts_code` String,
    `trade_date` Date,
    `close` Float64,
    `turnover_rate` Float64,
    `turnover_rate_f` Float64,
    `volume_ratio` Nullable(Float64),
    `pe` Nullable(Float64),
    `pe_ttm` Nullable(Float64),
    `pb` Nullable(Float64),
    `ps` Nullable(Float64),
    `ps_ttm` Nullable(Float64),
    `dv_ratio` Nullable(Float64),
    `dv_ttm` Nullable(Float64),
    `total_share` Float64,
    `float_share` Float64,
    `free_share` Float64,
    `total_mv` Float64,
    `circ_mv` Float64
)
ENGINE = MergeTree
PARTITION BY toYYYYMM(`trade_date`)
ORDER BY (ts_code,trade_date)
SETTINGS index_granularity = 8192
