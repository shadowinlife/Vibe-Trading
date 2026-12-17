CREATE TABLE ashare.stk_margin_coll
(
    `trade_date` Date,
    `ts_code` String,
    `seq_no` Int64,
    `name` String,
    `pre_qty` Float64,
    `change_qty` Float64,
    `qty` Float64,
    `guar_mcap` Float64,
    `total_mcap` Float64,
    `guar_ratio` Float64
)
ENGINE = MergeTree
PARTITION BY toYYYYMM(`trade_date`)
ORDER BY (trade_date,ts_code,seq_no)
SETTINGS index_granularity = 8192
