# cb_call

可转债赎回信息

| 项 | 值 |
|---|---|
| 领域 | `cb` |
| 资产类别 | `cb` |
| 粒度 | 标的-公告 |
| 主键 | `ts_code`, `ann_date` |
| 日期列 | `ann_date`（Date） |
| 数据水位 | 2026-12-16（落后 0 自然日） |
| 新鲜度 SLA | 14 天 |
| 权威行情表 | 否 |
| 可估值 | 否 |
| 状态 | ok |
| 行数 | 500 |
| 列数 | 11 |

## 单位

| 列 | 单位 |
|---|---|
| `call_price` | 元 |
| `call_price_tax` | 元 |
| `call_vol` | 张 |
| `call_amount` | 万元 |

## 注意事项

- 按 ann_date 增量；call_amount 万元

## 相关表

[`cb_basic`](cb_basic.md), [`cb_issue`](cb_issue.md)

## 列清单（11 列，有注释 11 列）

| # | 列 | 类型 | 注释 |
|---:|---|---|---|
| 1 | `ts_code` | `String` | source=tushare cb_call; desc=转债代码 |
| 2 | `call_type` | `String` | source=tushare cb_call; desc=赎回类型：到赎、强赎 |
| 3 | `is_call` | `String` | source=tushare cb_call; desc=是否赎回：已满足强赎条件、公告提示强赎、公告实施强赎、公告到期赎回、公告不强赎 |
| 4 | `ann_date` | `Date` | source=tushare cb_call; desc=公告/提示日期 |
| 5 | `call_date` | `String` | source=tushare cb_call; desc=赎回日期 |
| 6 | `call_price` | `String` | unit=yuan (CNY); caliber=含税，元/张; source=tushare cb_call; desc=赎回价格(含税，元/张) |
| 7 | `call_price_tax` | `String` | unit=yuan (CNY); caliber=扣税，元/张; source=tushare cb_call; desc=赎回价格(扣税，元/张) |
| 8 | `call_vol` | `String` | unit=张; source=tushare cb_call; desc=赎回债券数量(张) |
| 9 | `call_amount` | `String` | unit=万元 (ten-thousand CNY); source=tushare cb_call; desc=赎回金额(万元) |
| 10 | `payment_date` | `String` | source=tushare cb_call; desc=行权后款项到账日 |
| 11 | `call_reg_date` | `String` | source=tushare cb_call; desc=赎回登记日 |
