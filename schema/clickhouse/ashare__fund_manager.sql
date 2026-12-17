CREATE TABLE ashare.fund_manager
(
    `ts_code` String,
    `ann_date` String,
    `name` String,
    `gender` String,
    `birth_year` String,
    `edu` String,
    `nationality` String,
    `begin_date` String,
    `end_date` String,
    `resume` String
)
ENGINE = MergeTree
ORDER BY (ts_code,name,begin_date)
SETTINGS index_granularity = 8192
