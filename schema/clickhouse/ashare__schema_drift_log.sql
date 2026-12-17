CREATE TABLE ashare.schema_drift_log
(
    `event_time` DateTime,
    `target_table` String,
    `event_type` String,
    `column_name` String,
    `detail` String
)
ENGINE = MergeTree
ORDER BY (target_table, event_time)
SETTINGS index_granularity = 8192
