CREATE TABLE ashare.cb_basic
(
    `ts_code` String,
    `bond_full_name` String,
    `bond_short_name` String,
    `cb_type` String,
    `cb_code` String,
    `stk_code` String,
    `stk_short_name` String,
    `maturity` Float64,
    `par` Float64,
    `issue_price` Float64,
    `issue_size` Float64,
    `remain_size` Nullable(Float64),
    `value_date` String,
    `maturity_date` String,
    `rate_type` String,
    `coupon_rate` Nullable(Float64),
    `add_rate` Nullable(Float64),
    `pay_per_year` Int64,
    `list_date` String,
    `delist_date` String,
    `exchange` String,
    `conv_start_date` String,
    `conv_end_date` String,
    `conv_stop_date` String,
    `first_conv_price` Nullable(Float64),
    `conv_price` Nullable(Float64),
    `rate_clause` String
)
ENGINE = MergeTree
ORDER BY (ts_code)
SETTINGS index_granularity = 8192
