CREATE TABLE ashare.stk_kpl_concept
(
    `trade_date` Date,
    `ts_code` String,
    `name` String,
    `z_t_num` String,
    `up_num` String
)
ENGINE = MergeTree
PARTITION BY toYYYYMM(`trade_date`)
ORDER BY (trade_date,ts_code)
SETTINGS index_granularity = 8192
