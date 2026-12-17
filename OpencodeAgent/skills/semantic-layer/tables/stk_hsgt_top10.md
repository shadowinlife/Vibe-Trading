# stk_hsgt_top10

沪深股通十大成交股（北向活跃股）

| 项 | 值 |
|---|---|
| 领域 | `moneyflow` |
| 资产类别 | `stock` |
| 粒度 | 交易日-标的-市场-排名 |
| 主键 | `trade_date`, `ts_code`, `market_type`, `rank` |
| 日期列 | `trade_date`（Date） |
| 数据水位 | 2026-12-16（落后 0 自然日） |
| 新鲜度 SLA | 1 天 |
| 权威行情表 | 否 |
| 可估值 | 否 |
| 状态 | ok |
| 行数 | 51,390 |
| 列数 | 11 |

## 单位

| 列 | 单位 |
|---|---|
| `amount` | 元 |
| `net_amount` | 元 |
| `buy` | 元 |
| `sell` | 元 |

## 注意事项

- 金额元；market_type 区分沪/深股通，rank 1-10；close/change 列注释 needs_review

## 相关表

[`stk_moneyflow_hsgt`](stk_moneyflow_hsgt.md), [`stk_ggt_top10`](stk_ggt_top10.md)

## 列清单（11 列，有注释 11 列）

| # | 列 | 类型 | 注释 |
|---:|---|---|---|
| 1 | `trade_date` | `Date` | source=tushare hsgt_top10; desc=交易日期 |
| 2 | `ts_code` | `String` | source=tushare hsgt_top10; desc=股票代码 |
| 3 | `name` | `String` | source=tushare hsgt_top10; desc=股票名称 |
| 4 | `close` | `Float64` | source=tushare hsgt_top10; desc=收盘价; needs_review=1 |
| 5 | `change` | `Float64` | source=tushare hsgt_top10; desc=涨跌额; needs_review=1 |
| 6 | `rank` | `Int64` | source=tushare hsgt_top10; desc=资金排名 |
| 7 | `market_type` | `Int64` | source=tushare hsgt_top10; desc=市场类型（1：沪市 3：深市） |
| 8 | `amount` | `Float64` | unit=yuan (CNY); source=tushare hsgt_top10; desc=成交金额（元） |
| 9 | `net_amount` | `String` | unit=yuan (CNY); source=tushare hsgt_top10; desc=净成交金额（元） |
| 10 | `buy` | `String` | unit=yuan (CNY); source=tushare hsgt_top10; desc=买入金额（元） |
| 11 | `sell` | `String` | unit=yuan (CNY); source=tushare hsgt_top10; desc=卖出金额（元） |
