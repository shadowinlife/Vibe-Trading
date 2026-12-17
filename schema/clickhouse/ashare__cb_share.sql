CREATE TABLE ashare.cb_share
(
    `ts_code` String,
    `bond_short_name` String,
    `publish_date` Date,
    `end_date` String,
    `issue_size` Float64,
    `convert_price_initial` Float64,
    `convert_price` Float64,
    `convert_val` Float64,
    `convert_vol` Float64,
    `convert_ratio` Float64,
    `acc_convert_val` Float64,
    `acc_convert_vol` Float64,
    `acc_convert_ratio` Float64,
    `remain_size` Float64,
    `total_shares` Float64
)
ENGINE = MergeTree
PARTITION BY toYYYYMM(`publish_date`)
ORDER BY (ts_code,publish_date,end_date)
SETTINGS index_granularity = 8192
