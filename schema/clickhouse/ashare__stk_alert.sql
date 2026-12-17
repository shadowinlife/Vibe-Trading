CREATE TABLE ashare.stk_alert
(
    `ts_code` String,
    `name` String,
    `start_date` Date,
    `end_date` String,
    `type` String
)
ENGINE = MergeTree
PARTITION BY toYYYYMM(`start_date`)
ORDER BY (ts_code,start_date,end_date,type)
SETTINGS index_granularity = 8192
