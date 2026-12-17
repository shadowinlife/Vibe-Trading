CREATE TABLE ashare.fund_nav
(
    `ts_code` String,
    `ann_date` String,
    `nav_date` Date,
    `unit_nav` Float64,
    `accum_nav` Float64,
    `accum_div` Nullable(Float64),
    `net_asset` String,
    `adj_nav` Nullable(Float64),
    `update_flag` String
)
ENGINE = MergeTree
PARTITION BY toYYYYMM(`nav_date`)
ORDER BY (ts_code,nav_date)
SETTINGS index_granularity = 8192
