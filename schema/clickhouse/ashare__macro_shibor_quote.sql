CREATE TABLE ashare.macro_shibor_quote
(
    `date` String,
    `bank` String,
    `on_b` Float64,
    `on_a` Float64,
    `1w_b` Float64,
    `1w_a` Float64,
    `2w_b` Float64,
    `2w_a` Float64,
    `1m_b` Float64,
    `1m_a` Float64,
    `3m_b` Float64,
    `3m_a` Float64,
    `6m_b` Float64,
    `6m_a` Float64,
    `9m_b` Float64,
    `9m_a` Float64,
    `1y_b` Float64,
    `1y_a` Float64
)
ENGINE = MergeTree
ORDER BY (date,bank)
SETTINGS index_granularity = 8192
