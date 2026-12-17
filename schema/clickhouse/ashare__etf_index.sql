CREATE TABLE ashare.etf_index
(
    `ts_code` String,
    `indx_name` String,
    `indx_csname` String,
    `pub_party_name` String,
    `pub_date` String,
    `base_date` String,
    `bp` Nullable(Float64),
    `adj_circle` String
)
ENGINE = MergeTree
ORDER BY (ts_code)
SETTINGS index_granularity = 8192
