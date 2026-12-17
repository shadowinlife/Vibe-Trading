CREATE TABLE ashare.stk_top_list
(
    `trade_date` Date COMMENT 'source=tushare top_list; desc=交易日期',
    `ts_code` String COMMENT 'source=tushare top_list; desc=股票代码(ts_code格式, 如000001.SZ)',
    `name` String COMMENT 'source=tushare top_list; desc=股票名称',
    `close` Float64 COMMENT 'unit=yuan (CNY); adjust=raw; source=tushare top_list; desc=收盘价',
    `pct_chg` Float64 COMMENT 'unit=percent (%); source=tushare top_list; desc=涨跌幅',
    `turnover_rate` Float64 COMMENT 'unit=percent (%); source=tushare top_list; desc=换手率',
    `amount` Float64 COMMENT 'unit=yuan (CNY); caliber=文档样例验证为元; source=tushare top_list; desc=总成交额; ambiguous_with=l_amount',
    `l_sell` Float64 COMMENT 'unit=yuan (CNY); source=tushare top_list; desc=龙虎榜卖出额',
    `l_buy` Float64 COMMENT 'unit=yuan (CNY); source=tushare top_list; desc=龙虎榜买入额',
    `l_amount` Float64 COMMENT 'unit=yuan (CNY); source=tushare top_list; desc=龙虎榜成交额; ambiguous_with=amount',
    `net_amount` Float64 COMMENT 'unit=yuan (CNY); source=tushare top_list; desc=龙虎榜净买入额; ambiguous_with=net_rate',
    `net_rate` Float64 COMMENT 'unit=percent (%); source=tushare top_list; desc=龙虎榜净买额占比; ambiguous_with=net_amount',
    `amount_rate` Float64 COMMENT 'unit=percent (%); source=tushare top_list; desc=龙虎榜成交额占比',
    `float_values` Float64 COMMENT 'unit=yuan (CNY); source=tushare top_list; desc=当日流通市值',
    `reason` String COMMENT 'source=tushare top_list; desc=上榜理由'
)
ENGINE = MergeTree
PARTITION BY toYYYYMM(trade_date)
ORDER BY (ts_code, trade_date)
SETTINGS index_granularity = 8192
