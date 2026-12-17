CREATE TABLE ashare.idx_dc_concept
(
    `theme_code` String,
    `trade_date` Date,
    `name` String,
    `pct_chg` String,
    `hot` String,
    `sort` String,
    `strength` String,
    `z_t_num` String,
    `main_change` String,
    `lead_stock` String,
    `lead_stock_code` String,
    `lead_stock_pct_change` String
)
ENGINE = MergeTree
PARTITION BY toYYYYMM(`trade_date`)
ORDER BY (theme_code,trade_date)
SETTINGS index_granularity = 8192
