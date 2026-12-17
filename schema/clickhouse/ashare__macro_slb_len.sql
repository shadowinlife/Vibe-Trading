CREATE TABLE ashare.macro_slb_len
(
    `trade_date` Date,
    `ob` Float64,
    `auc_amount` Nullable(Float64),
    `repo_amount` Nullable(Float64),
    `repay_amount` Nullable(Float64),
    `cb` Float64
)
ENGINE = MergeTree
PARTITION BY toYYYYMM(`trade_date`)
ORDER BY (trade_date)
SETTINGS index_granularity = 8192
