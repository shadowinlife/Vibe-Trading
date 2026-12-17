CREATE TABLE ashare.stk_ggt_top10
(
    `trade_date` Date,
    `ts_code` String,
    `name` String,
    `close` Float64,
    `p_change` Float64,
    `rank` Int64,
    `market_type` Int64,
    `amount` String,
    `net_amount` String,
    `sh_amount` Nullable(Float64),
    `sh_net_amount` Nullable(Float64),
    `sh_buy` Nullable(Float64),
    `sh_sell` Nullable(Float64),
    `sz_amount` Nullable(Float64),
    `sz_net_amount` Nullable(Float64),
    `sz_buy` Nullable(Float64),
    `sz_sell` Nullable(Float64)
)
ENGINE = MergeTree
PARTITION BY toYYYYMM(`trade_date`)
ORDER BY (trade_date,ts_code,market_type,rank)
SETTINGS index_granularity = 8192
