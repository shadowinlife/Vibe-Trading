CREATE TABLE ashare.dim_etf_index_map
(
    `etf_code` String,
    `index_code` String,
    `match_method` LowCardinality(String),
    `confidence` Float64
)
ENGINE = MergeTree
ORDER BY etf_code
SETTINGS index_granularity = 8192
