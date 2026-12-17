CREATE TABLE ashare.cb_issue
(
    `ts_code` String,
    `ann_date` Date,
    `res_ann_date` String,
    `plan_issue_size` Nullable(Float64),
    `issue_size` Float64,
    `issue_price` Float64,
    `issue_type` String,
    `onl_code` String,
    `onl_name` String,
    `onl_date` String,
    `onl_size` Nullable(Float64),
    `onl_pch_vol` Nullable(Float64),
    `onl_pch_num` Nullable(Float64),
    `onl_pch_excess` Nullable(Float64),
    `shd_ration_code` String,
    `shd_ration_name` String,
    `shd_ration_date` String,
    `shd_ration_record_date` String,
    `shd_ration_pay_date` String,
    `shd_ration_price` Float64,
    `shd_ration_ratio` Nullable(Float64),
    `shd_ration_size` Nullable(Float64),
    `offl_size` Nullable(Float64)
)
ENGINE = MergeTree
PARTITION BY toYYYYMM(`ann_date`)
ORDER BY (ts_code,ann_date)
SETTINGS index_granularity = 8192
