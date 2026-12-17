CREATE TABLE ashare.stk_ggt_daily
(
    `trade_date` Date,
    `buy_amount` Float64,
    `buy_volume` Float64,
    `sell_amount` Float64,
    `sell_volume` Float64
)
ENGINE = MergeTree
PARTITION BY toYYYYMM(`trade_date`)
ORDER BY (trade_date)
SETTINGS index_granularity = 8192
