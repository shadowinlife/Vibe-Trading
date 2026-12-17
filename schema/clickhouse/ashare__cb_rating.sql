CREATE TABLE ashare.cb_rating
(
    `ts_code` String,
    `ann_date` String,
    `rating_date` String,
    `rating_com_name` String,
    `rating_way` String,
    `rating_type` String,
    `rating` String,
    `rating_outlook` String
)
ENGINE = MergeTree
ORDER BY (ts_code,ann_date,rating_com_name)
SETTINGS index_granularity = 8192
