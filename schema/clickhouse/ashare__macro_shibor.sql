CREATE TABLE ashare.macro_shibor
(
    `date` String,
    `on` Float64,
    `1w` Float64,
    `2w` Float64,
    `1m` Float64,
    `3m` Float64,
    `6m` Float64,
    `9m` Float64,
    `1y` Float64
)
ENGINE = MergeTree
ORDER BY (date)
SETTINGS index_granularity = 8192
