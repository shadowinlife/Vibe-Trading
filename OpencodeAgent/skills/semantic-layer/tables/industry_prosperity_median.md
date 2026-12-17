# industry_prosperity_median

申万一级行业景气度中位数（PIT 成分股最新披露 or_yoy/netprofit_yoy 中位数，管道自算）

| 项 | 值 |
|---|---|
| 领域 | `ops` |
| 资产类别 | `board` |
| 粒度 | 行业-交易日 |
| 主键 | `l1_code`, `trade_date` |
| 日期列 | `trade_date`（Date） |
| 数据水位 | 2026-12-16（落后 0 自然日） |
| 新鲜度 SLA | 2 天 |
| 权威行情表 | 否 |
| 可估值 | 否 |
| 状态 | ok |
| 行数 | 125,519 |
| 列数 | 6 |

## 单位

| 列 | 单位 |
|---|---|
| `revenue_yoy_median` | 百分比 |
| `profit_yoy_median` | 百分比 |
| `sample_count` | 只 |

## 注意事项

- computed 派生量；fin_indicator latest-revision-wins，当日增量正确，历史回灌为近似值

## 相关表

[`industry_congestion`](industry_congestion.md), [`idx_sw_member_all`](idx_sw_member_all.md)

## 列清单（6 列，有注释 6 列）

| # | 列 | 类型 | 注释 |
|---:|---|---|---|
| 1 | `trade_date` | `Date` | source=computed; desc=计算基准交易日 |
| 2 | `l1_code` | `String` | source=idx_sw_member_all.l1_code; desc=申万一级行业代码(如801010.SI) |
| 3 | `l1_name` | `String` | source=idx_sw_member_all.l1_name; desc=申万一级行业名称 |
| 4 | `revenue_yoy_median` | `Nullable(Float64)` | unit=percent (%); caliber=当日PIT成分股(in_date<=d且(out_date=0或out_date>d),每股取最新in_date)各自最新已披露报告期(ann_date<=d的最大end_date,回看550天)or_yoy的精确中位数(偶数样本取中间两值均值); 缺失同比以0入库无法区分; fin_indicator最新修订覆盖使历史回灌为近似值; source=computed(fin_indicator.or_yoy+idx_sw_member_all); desc=行业营收同比中位数 |
| 5 | `profit_yoy_median` | `Nullable(Float64)` | unit=percent (%); caliber=同revenue_yoy_median口径,取netprofit_yoy(归母净利润同比); source=computed(fin_indicator.netprofit_yoy+idx_sw_member_all); desc=行业归母利润同比中位数 |
| 6 | `sample_count` | `UInt32` | unit=stocks; caliber=参与中位数的成分股数(有最新披露报告者); source=computed; desc=样本股数 |
