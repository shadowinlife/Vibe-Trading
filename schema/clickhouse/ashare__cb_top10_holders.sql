CREATE TABLE ashare.cb_top10_holders
(
    `ts_code` String,
    `end_date` String,
    `holder_rank` Int64,
    `holder_name` String,
    `hold_amount` Float64,
    `hold_ratio` Float64
)
ENGINE = MergeTree
ORDER BY (ts_code,end_date,holder_name)
SETTINGS index_granularity = 8192
