CREATE TABLE ashare.stk_nineturn
(
    `ts_code` String,
    `trade_date` Date,
    `freq` String,
    `open` Float64,
    `high` Float64,
    `low` Float64,
    `close` Float64,
    `vol` Float64,
    `amount` Float64,
    `up_count` Float64,
    `down_count` Float64,
    `nine_up_turn` String,
    `nine_down_turn` String
)
ENGINE = MergeTree
PARTITION BY toYYYYMM(trade_date)
ORDER BY (ts_code,trade_date,freq)
SETTINGS index_granularity = 8192
