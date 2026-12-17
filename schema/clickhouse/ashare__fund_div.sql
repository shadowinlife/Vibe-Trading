CREATE TABLE ashare.fund_div
(
    `ts_code` String,
    `ann_date` Date,
    `imp_anndate` String,
    `base_date` String,
    `div_proc` String,
    `record_date` String,
    `ex_date` String,
    `pay_date` String,
    `earpay_date` String,
    `net_ex_date` String,
    `div_cash` Float64,
    `base_unit` Nullable(Float64),
    `ear_distr` Float64,
    `ear_amount` Nullable(Float64),
    `account_date` String,
    `base_year` String
)
ENGINE = MergeTree
PARTITION BY toYYYYMM(`ann_date`)
ORDER BY (ts_code,ann_date,div_proc)
SETTINGS index_granularity = 8192
