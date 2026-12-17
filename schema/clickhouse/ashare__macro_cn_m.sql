CREATE TABLE ashare.macro_cn_m
(
    `month` String,
    `m0` Float64,
    `m0_yoy` Nullable(Float64),
    `m0_mom` Nullable(Float64),
    `m1` Float64,
    `m1_yoy` Nullable(Float64),
    `m1_mom` Nullable(Float64),
    `m2` Nullable(Float64),
    `m2_yoy` Nullable(Float64),
    `m2_mom` Nullable(Float64)
)
ENGINE = MergeTree
ORDER BY (month)
SETTINGS index_granularity = 8192
