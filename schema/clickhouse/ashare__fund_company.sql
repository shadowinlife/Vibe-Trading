CREATE TABLE ashare.fund_company
(
    `name` String,
    `shortname` String,
    `province` String,
    `city` String,
    `address` String,
    `phone` String,
    `office` String,
    `website` String,
    `chairman` String,
    `manager` String,
    `reg_capital` Nullable(Float64),
    `setup_date` String,
    `end_date` String,
    `employees` Nullable(Float64),
    `main_business` String,
    `org_code` String,
    `credit_code` String
)
ENGINE = MergeTree
ORDER BY (name)
SETTINGS index_granularity = 8192
