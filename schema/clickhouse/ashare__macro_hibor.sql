CREATE TABLE ashare.macro_hibor
(
    `date` String,
    `on` Float64,
    `1w` Float64,
    `2w` Float64,
    `1m` Float64,
    `2m` Float64,
    `3m` Float64,
    `6m` Float64,
    `12m` Float64
)
ENGINE = MergeTree
ORDER BY (date)
SETTINGS index_granularity = 8192
