CREATE TABLE ashare.stk_auction_close
(
    `ts_code` String,
    `trade_date` Date,
    `close` Float64,
    `open` Float64,
    `high` Float64,
    `low` Float64,
    `vol` Float64,
    `amount` Float64,
    `vwap` Float64
)
ENGINE = MergeTree
PARTITION BY toYYYYMM(`trade_date`)
ORDER BY (ts_code,trade_date)
SETTINGS index_granularity = 8192
