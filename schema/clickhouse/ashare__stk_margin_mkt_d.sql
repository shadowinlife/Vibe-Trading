CREATE TABLE ashare.stk_margin_mkt_d
(
    `trade_date` Date,
    `fin_balance` Float64,
    `sec_balance` Float64,
    `total_balance` Float64,
    `balance_ratio` Float64,
    `fin_buy_amt` Float64,
    `sec_sell_amt` Float64,
    `total_trade_amt` Float64,
    `trade_amt_ratio` Float64,
    `broker_num` Int64,
    `branch_num` Int64,
    `individual_investor_num` Float64,
    `institution_investor_num` Int64,
    `trading_investor_num` Int64,
    `debt_investor_num` Int64,
    `collateral_sec_mcap` Float64,
    `collateral_cash` Float64,
    `collateral_total` Float64,
    `maintenance_ratio` Float64
)
ENGINE = MergeTree
PARTITION BY toYYYYMM(`trade_date`)
ORDER BY (trade_date)
SETTINGS index_granularity = 8192
