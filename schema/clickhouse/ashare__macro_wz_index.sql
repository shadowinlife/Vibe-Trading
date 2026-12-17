CREATE TABLE ashare.macro_wz_index
(
    `date` String,
    `comp_rate` Float64,
    `center_rate` String,
    `micro_rate` String,
    `cm_rate` String,
    `sdb_rate` Float64,
    `om_rate` String,
    `aa_rate` String,
    `m1_rate` Float64,
    `m3_rate` Float64,
    `m6_rate` Float64,
    `m12_rate` Float64,
    `long_rate` Float64
)
ENGINE = MergeTree
ORDER BY (date)
SETTINGS index_granularity = 8192
