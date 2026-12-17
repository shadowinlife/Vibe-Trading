CREATE TABLE ashare.stk_limit_list_ths
(
    `trade_date` Date,
    `ts_code` String,
    `name` String,
    `price` Float64,
    `pct_chg` Float64,
    `open_num` Nullable(Float64),
    `lu_desc` String,
    `limit_type` String,
    `tag` String,
    `status` String,
    `limit_order` Float64,
    `limit_amount` Float64,
    `turnover_rate` Float64,
    `free_float` Float64,
    `lu_limit_order` String,
    `limit_up_suc_rate` Nullable(Float64),
    `turnover` Float64,
    `market_type` String
)
ENGINE = MergeTree
PARTITION BY toYYYYMM(`trade_date`)
ORDER BY (trade_date,ts_code,limit_type)
SETTINGS index_granularity = 8192
