CREATE TABLE ashare.stk_adj_factor
(
    `ts_code` String,
    `trade_date` Date,
    `adj_factor` Float64
)
ENGINE = MergeTree
PARTITION BY toYYYYMM(`trade_date`)
ORDER BY (ts_code,trade_date)
SETTINGS index_granularity = 8192
