CREATE TABLE ashare.idx_ths_classify
(
    `ts_code` String,
    `name` String,
    `count` Nullable(Float64),
    `exchange` String,
    `list_date` String,
    `type` String
)
ENGINE = MergeTree
ORDER BY (ts_code)
SETTINGS index_granularity = 8192
