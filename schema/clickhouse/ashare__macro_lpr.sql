CREATE TABLE ashare.macro_lpr
(
    `date` String,
    `1y` Float64,
    `5y` Float64
)
ENGINE = MergeTree
ORDER BY (date)
SETTINGS index_granularity = 8192
