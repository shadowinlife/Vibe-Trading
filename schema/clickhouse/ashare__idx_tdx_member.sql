CREATE TABLE ashare.idx_tdx_member
(
    `ts_code` String,
    `trade_date` Date,
    `con_code` String,
    `con_name` String
)
ENGINE = MergeTree
PARTITION BY toYYYYMM(`trade_date`)
ORDER BY (trade_date,ts_code,con_code)
SETTINGS index_granularity = 8192
