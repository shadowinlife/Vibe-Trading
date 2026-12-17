CREATE TABLE ashare.macro_cn_cpi
(
    `month` String,
    `nt_val` Float64,
    `nt_yoy` Float64,
    `nt_mom` Nullable(Float64),
    `nt_accu` Nullable(Float64),
    `town_val` Nullable(Float64),
    `town_yoy` Nullable(Float64),
    `town_mom` Nullable(Float64),
    `town_accu` Nullable(Float64),
    `cnt_val` Nullable(Float64),
    `cnt_yoy` Nullable(Float64),
    `cnt_mom` Nullable(Float64),
    `cnt_accu` Nullable(Float64)
)
ENGINE = MergeTree
ORDER BY (month)
SETTINGS index_granularity = 8192
