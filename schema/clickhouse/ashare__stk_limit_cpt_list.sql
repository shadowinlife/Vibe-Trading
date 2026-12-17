CREATE TABLE ashare.stk_limit_cpt_list
(
    `ts_code` String,
    `name` String,
    `trade_date` Date,
    `days` Int64,
    `up_stat` String,
    `cons_nums` String,
    `up_nums` Int64,
    `pct_chg` Float64,
    `rank` Int64
)
ENGINE = MergeTree
PARTITION BY toYYYYMM(`trade_date`)
ORDER BY (trade_date,ts_code)
SETTINGS index_granularity = 8192
