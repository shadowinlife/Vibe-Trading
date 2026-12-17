CREATE TABLE ashare.cb_call
(
    `ts_code` String,
    `call_type` String,
    `is_call` String,
    `ann_date` Date,
    `call_date` String,
    `call_price` String,
    `call_price_tax` String,
    `call_vol` String,
    `call_amount` String,
    `payment_date` String,
    `call_reg_date` String
)
ENGINE = MergeTree
PARTITION BY toYYYYMM(`ann_date`)
ORDER BY (ts_code,ann_date)
SETTINGS index_granularity = 8192
