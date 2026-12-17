CREATE TABLE ashare.macro_cn_gdp
(
    `quarter` String,
    `gdp` Float64,
    `gdp_yoy` Nullable(Float64),
    `pi` Float64,
    `pi_yoy` Nullable(Float64),
    `si` Float64,
    `si_yoy` Nullable(Float64),
    `ti` Float64,
    `ti_yoy` Nullable(Float64)
)
ENGINE = MergeTree
ORDER BY (quarter)
SETTINGS index_granularity = 8192
