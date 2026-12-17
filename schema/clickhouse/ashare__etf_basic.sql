CREATE TABLE ashare.etf_basic
(
    `ts_code` String,
    `csname` String,
    `extname` String,
    `cname` String,
    `index_code` String,
    `index_name` String,
    `setup_date` String,
    `list_date` String,
    `list_status` String,
    `exchange` String,
    `mgr_name` String,
    `custod_name` String,
    `mgt_fee` Nullable(Float64),
    `etf_type` String
)
ENGINE = MergeTree
ORDER BY (ts_code)
SETTINGS index_granularity = 8192
