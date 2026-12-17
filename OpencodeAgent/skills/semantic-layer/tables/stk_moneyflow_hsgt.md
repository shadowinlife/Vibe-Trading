# stk_moneyflow_hsgt

沪深港通资金（北向/南向）

| 项 | 值 |
|---|---|
| 领域 | `moneyflow` |
| 资产类别 | `market` |
| 粒度 | 交易日 |
| 主键 | `trade_date` |
| 日期列 | `trade_date`（Date） |
| 数据水位 | 2026-12-16（落后 0 自然日） |
| 新鲜度 SLA | 1 天 |
| 权威行情表 | 否 |
| 可估值 | 否 |
| 状态 | ok |
| 行数 | 2,375 |
| 列数 | 7 |

## 单位

| 列 | 单位 |
|---|---|
| `north_money` | 百万元 |
| `south_money` | 百万元 |
| `hgt` | 百万元 |
| `sgt` | 百万元 |

## 注意事项

- 单位百万元（输出 million CNY factor 1）
- 2024-08-19 起北向不再披露日度净买入，hgt/sgt/north_money 已是成交额语义，不是净流入

## 相关表

[`trade_calendar`](trade_calendar.md), [`stk_hsgt_top10`](stk_hsgt_top10.md)

## 列清单（7 列，有注释 7 列）

| # | 列 | 类型 | 注释 |
|---:|---|---|---|
| 1 | `trade_date` | `Date` | source=tushare moneyflow_hsgt; desc=交易日期 |
| 2 | `ggt_ss` | `String` | unit=百万元 (million CNY); caliber=tushare原生单位(上游#1484经HKEX官方统计逐位交叉验证); 2024-08-19披露改革后为成交额语义; P1.4"万元"判定系误读换手时代值, 2026-10-10对齐轮修正; source=tushare moneyflow_hsgt; desc=港股通(上海)资金流向 |
| 3 | `ggt_sz` | `String` | unit=百万元 (million CNY); caliber=tushare原生单位(上游#1484经HKEX官方统计逐位交叉验证); 2024-08-19披露改革后为成交额语义; P1.4"万元"判定系误读换手时代值, 2026-10-10对齐轮修正; source=tushare moneyflow_hsgt; desc=港股通(深圳)资金流向 |
| 4 | `hgt` | `String` | unit=百万元 (million CNY); caliber=tushare原生单位(上游#1484经HKEX官方统计逐位交叉验证); 2024-08-19后为成交额语义非净买入; P1.4"万元"判定系误读换手时代值(375048.34百万元≈3750亿为换手数量级), 2026-10-10对齐轮修正; source=tushare moneyflow_hsgt; desc=沪股通(北向上海)资金流; ambiguous_with=north_money |
| 5 | `sgt` | `String` | unit=百万元 (million CNY); caliber=tushare原生单位(上游#1484经HKEX官方统计逐位交叉验证); 2024-08-19后为成交额语义非净买入; P1.4"万元"判定系误读换手时代值, 2026-10-10对齐轮修正; source=tushare moneyflow_hsgt; desc=深股通(北向深圳)资金流 |
| 6 | `north_money` | `String` | unit=百万元 (million CNY); caliber=north_money=hgt+sgt; tushare原生单位(上游#1484经HKEX官方统计逐位交叉验证); 2024-08-19后为成交额语义非净买入; P1.4"万元"判定系误读换手时代值, 2026-10-10对齐轮修正; source=tushare moneyflow_hsgt; desc=北向资金; ambiguous_with=south_money |
| 7 | `south_money` | `String` | unit=百万元 (million CNY); caliber=south_money=ggt_ss+ggt_sz; tushare原生单位(与北向同表同API, |
