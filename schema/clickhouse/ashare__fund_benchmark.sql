CREATE TABLE ashare.fund_benchmark
(
    `ts_code` String,
    `symbol` String,
    `name` String,
    `fullname` String,
    `bmk_level` String,
    `bmk_type` String,
    `bmk_src` String,
    `idx_type` String
)
ENGINE = MergeTree
ORDER BY (ts_code)
SETTINGS index_granularity = 8192
