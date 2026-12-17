CREATE TABLE ashare.idx_ths_member
(
    `ts_code` String,
    `con_code` String,
    `con_name` String
)
ENGINE = MergeTree
ORDER BY (ts_code,con_code)
SETTINGS index_granularity = 8192
