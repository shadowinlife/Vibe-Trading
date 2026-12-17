CREATE TABLE ashare.fin_report_rc
(
    `ts_code` String,
    `name` String,
    `report_date` Date,
    `report_title` String,
    `report_type` String,
    `classify` String,
    `org_name` String,
    `author_name` String,
    `quarter` String,
    `op_rt` Nullable(Float64),
    `op_pr` Nullable(Float64),
    `tp` Nullable(Float64),
    `np` Nullable(Float64),
    `eps` Float64,
    `pe` Nullable(Float64),
    `rd` Nullable(Float64),
    `roe` Nullable(Float64),
    `ev_ebitda` Nullable(Float64),
    `rating` String,
    `max_price` Nullable(Float64),
    `min_price` Nullable(Float64)
)
ENGINE = MergeTree
PARTITION BY toYYYYMM(`report_date`)
ORDER BY (ts_code,report_date,org_name,quarter,report_title)
SETTINGS index_granularity = 8192
