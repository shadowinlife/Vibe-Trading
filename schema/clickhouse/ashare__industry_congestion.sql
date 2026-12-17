-- ClickHouse DDL snapshot: ashare.industry_congestion (exported by tools/clickhouse_export_ddl.py)
CREATE TABLE ashare.industry_congestion
(
    `trade_date` Date,
    `l1_code` String,
    `l1_name` String,
    `amount_share` Float64,
    `amount_share_pctile_250` Nullable(Float64)
)
ENGINE = MergeTree
PARTITION BY toYYYYMM(trade_date)
ORDER BY (l1_code, trade_date)
SETTINGS index_granularity = 8192