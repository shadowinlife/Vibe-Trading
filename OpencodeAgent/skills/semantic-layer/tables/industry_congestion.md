# industry_congestion

申万一级行业拥挤度（成交金额占比 + 250 日滚动分位，管道自算）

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
| 行数 | 108,895 |
| 列数 | 5 |

## 单位

| 列 | 单位 |
|---|---|
| `amount_share` | 比值(0~1) |
| `amount_share_pctile_250` | 比值(0~1) |

## 注意事项

- computed 派生量；amount_share 与分位均为 0~1 比值，不是百分比

## 相关表

[`industry_prosperity_median`](industry_prosperity_median.md), [`idx_sw_daily`](idx_sw_daily.md)

## 列清单（5 列，有注释 5 列）

| # | 列 | 类型 | 注释 |
|---:|---|---|---|
| 1 | `trade_date` | `Date` | source=computed; desc=计算基准交易日 |
| 2 | `l1_code` | `String` | source=idx_sw_classify.index_code(level=L1,SW2021优先); desc=申万一级行业指数代码(如801010.SI) |
| 3 | `l1_name` | `String` | source=idx_sw_classify.industry_name; desc=申万一级行业名称(当前分类口径) |
| 4 | `amount_share` | `Float64` | unit=ratio (0~1); caliber=行业当日amount/当日全部L1行业amount合计(idx_sw_daily,单位约掉); source=computed(idx_sw_daily.amount+idx_sw_classify); desc=行业成交金额占比 |
| 5 | `amount_share_pctile_250` | `Nullable(Float64)` | unit=ratio (0~1); caliber=当日share在trailing窗口(400日历日内最近249个存量观测+当日,完整序列即250交易日)中的分位=(窗口内<=当日share的个数)/窗口大小; 序列首日=1.0; source=computed(industry_congestion存量序列); desc=成交占比250日滚动分位(拥挤度) |
