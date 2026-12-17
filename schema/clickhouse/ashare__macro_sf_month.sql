CREATE TABLE ashare.macro_sf_month
(
    `month` String,
    `inc_month` Float64,
    `inc_cumval` Float64,
    `stk_endval` Nullable(Float64)
)
ENGINE = MergeTree
ORDER BY (month)
SETTINGS index_granularity = 8192
