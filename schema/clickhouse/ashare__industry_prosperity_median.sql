-- ClickHouse DDL snapshot: ashare.industry_prosperity_median (exported by tools/clickhouse_export_ddl.py)
CREATE TABLE ashare.industry_prosperity_median
(
    `trade_date` Date,
    `l1_code` String,
    `l1_name` String,
    `revenue_yoy_median` Nullable(Float64),
    `profit_yoy_median` Nullable(Float64),
    `sample_count` UInt32
)
ENGINE = MergeTree
PARTITION BY toYYYYMM(trade_date)
ORDER BY (l1_code, trade_date)
SETTINGS index_granularity = 8192