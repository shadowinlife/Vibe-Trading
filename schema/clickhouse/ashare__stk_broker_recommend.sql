CREATE TABLE ashare.stk_broker_recommend
(
    `month` String,
    `broker` String,
    `ts_code` String,
    `name` String
)
ENGINE = MergeTree
ORDER BY (month,broker,ts_code)
SETTINGS index_granularity = 8192
