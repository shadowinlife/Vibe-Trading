CREATE TABLE ashare.fund_info
(
    `ts_code` String,
    `name` String,
    `management` String,
    `custodian` String,
    `fund_type` String,
    `found_date` String,
    `due_date` String,
    `list_date` String,
    `issue_date` String,
    `delist_date` String,
    `issue_amount` Float64,
    `m_fee` Float64,
    `c_fee` Float64,
    `duration_year` Float64,
    `p_value` Float64,
    `min_amount` Float64,
    `exp_return` String,
    `benchmark` String,
    `status` String,
    `invest_type` String,
    `type` String,
    `trustee` String,
    `purc_startdate` String,
    `redm_startdate` String,
    `market` String
)
ENGINE = MergeTree
ORDER BY ts_code
SETTINGS index_granularity = 8192
