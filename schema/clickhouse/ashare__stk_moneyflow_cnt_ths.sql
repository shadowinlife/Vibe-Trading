CREATE TABLE ashare.stk_moneyflow_cnt_ths
(
    `trade_date` Date,
    `ts_code` String,
    `name` String,
    `lead_stock` String,
    `close_price` Float64,
    `pct_chg` Float64,
    `industry_index` Float64,
    `company_num` Int64,
    `pct_change_stock` Float64,
    `net_buy_amount` Float64,
    `net_sell_amount` Float64,
    `net_amount` Float64
)
ENGINE = MergeTree
PARTITION BY toYYYYMM(`trade_date`)
ORDER BY (trade_date,ts_code)
SETTINGS index_granularity = 8192
