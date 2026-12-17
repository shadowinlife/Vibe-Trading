CREATE TABLE ashare.idx_anns
(
    `ann_date` Date,
    `title` String,
    `url` String,
    `source` String,
    `type` String
)
ENGINE = MergeTree
PARTITION BY toYYYYMM(`ann_date`)
ORDER BY (ann_date,title)
SETTINGS index_granularity = 8192
