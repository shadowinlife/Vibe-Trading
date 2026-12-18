# Paper trading

Ask the agent to start a local simulation with cash, optional positions and a chosen daily run. The Paper trading page shows accounts, holdings, fills, NAV and comparisons. Links prepare editable agent requests without submitting them. Reviewing a strategy alone never authorizes opening an account.

For a new journal omit `source_id`. The agent can use `include_review=true` on import to return both historical windows after acceptance. Read `entry_rules` for the exact inequality. Use the original source and version for forward tracking. The agent's track receipt includes the local simulation ID and comparison in `paper`. A failed follow-up read does not roll back creation. Reuse the original request ID when retrying. Only refresh a source with a complete updated export.

Review the execution assumptions. Paper uses raw prices and whole shares. Backtests can include slippage and fractional US shares. Daily strategies receive prior bars and target the next eligible open.

New accounts and forward shadows use automatic settlement by default. For a one-off simulation use `paper create --manual` or `automatic=false` on create. Existing accounts without tracking consent stay paused unless their operator explicitly enabled the legacy sweep. Check the actual task in Automations.

- Run the API or `vibe-trading automation worker` against the same local runtime root. No external cron is needed. The standalone worker handles tracking and thesis reviews only.
- Explicit `VIBE_TRADING_ENABLE_SCHEDULER=0` disables automatic work on that host. `VIBE_TRADING_PAPER_AUTO_SETTLE=0` disables its Paper and Shadow execution. An external invocation of `paper daily` remains a one-shot manual sweep that respects pauses.
- Use `vibe-trading automation status paper:<id>` and `pause`, `resume`, or `check` with the same key. A manual check does not change the recurring preference.

The worker waits until 30 minutes after the last applicable market close, skips completed dates and stopped shadows, and catches up in batches on restart. Hidden accounts continue to settle. Read the last check in the dashboard or the `daily` field of `paper_account` show. It records the last settlement check, not a heartbeat. Manual settlement remains available.

Routine work uses no model. AI diagnosis is a separate per-account opt-in and may cost money. When enabled, three consecutive transient failures, a journal lag of three valued sessions, or an integrity incident trigger read-only diagnosis. The configured model receives a reason code and fixed context only. Calls are grouped by reason per sweep. An unresolved issue with a diagnosis is not sent again. Failed diagnostics retry after 24 hours. Count usage once per row in `daily_diagnostics` as affected accounts share the same call. Missing usage stays unknown. File comparisons still require complete updated exports from the same source.

No broker receives orders. The database lives under `<runtime_root>/paper/paper.db`. Existing paper accounts are copied from the old database on first write. Their historical NAV stays separate from forward performance.

## CLI

```bash
vibe-trading paper create --label 'US research' --base-currency USD --cash 100000
vibe-trading paper list
vibe-trading paper show ACCOUNT_ID
vibe-trading paper order ACCOUNT_ID --symbol AAPL.US --side buy --qty 10 --request-id example-1
vibe-trading paper settle ACCOUNT_ID
vibe-trading paper history ACCOUNT_ID
vibe-trading paper create --label 'Strategy' --cash 100000 --base-currency USD --strategy-ref RUN_ID
```

The account detail returned by `paper show`, the API and the Agent includes
a `report.gap` date and reason when a close is pending, a balance fails
reconciliation, an excluded date interrupts the series or the adjusted
opening balance is nonpositive. Total return and maximum drawdown remain
unavailable until the series can be reconciled. An applied transfer counts
at the start of its own day. A missing close on that date cannot turn a
deposit into a gain. The chart leaves a gap and current ledger cash remains
visible separately. When the close discloses currency balances, their
converted sum must match recorded cash. Pending FX reservations stay in
that sum once and cannot exceed the original currency balance. Check
the frozen amounts, reservation and quote date with `paper history` to
inspect the original stored rows.

## API

Read with `GET /api/paper-accounts`, `GET /api/paper-accounts/{id}` or
`GET /api/paper-accounts/{id}/history`. Preview a daily run with
`GET /api/paper-strategy?run_id=RUN_ID`. Submit commands to
`POST /api/paper-accounts` under the settings write gate.

```json
{"action":"create","label":"US research","base_currency":"USD","cash":100000,"request_id":"example-1"}
```

Use `account_id` on subsequent requests. Actions include `order`, `cancel`,
`settle`, `attach`, `detach` and `hide`. Reuse the request ID on retries of
create, order, attach and detach. A conflicting payload returns HTTP 409 on
account creation. The server supplies the time. The old advance endpoint has
been retired. Read the account before retrying an interrupted settlement.

## External snapshots and replay

Use `paper_trade` in Agent or MCP, or send the same action to `POST /api/paper-accounts`. MCP takes the action separately and the remaining fields in `params`. Creation always opens a new ledger. Reuse the same request ID only to retry that creation. Opening holdings are settled whole shares in the chosen currency. Omit `snapshot` when using separate `cash` and `positions` fields.

```json
{"action":"create","label":"Mainland","base_currency":"CNY","interval":"5m","request_id":"mainland-example","snapshot":{"cash":50000,"positions":[{"symbol":"600519.SH","qty":100,"avg_cost":1200}]}}
```

```sh
vibe-trading paper create --label Mainland --base-currency CNY --interval 5m --snapshot '{"cash":50000,"positions":[]}'
vibe-trading paper simulate replay.json
vibe-trading paper reconcile audit.json
```

For a one-off simulation, put the following object in `replay.json` or pass it as `simulation` with `action="simulate"`. The optional account ID is a caller label. This action does not create, read or replace saved accounts.

```json
{"market":"cn_a","interval":"5m","account_state":{"cash":50000,"positions":[]},"from_date":"2026-10-20","to_date":"2026-10-20","orders":[{"symbol":"600000.SH","side":"buy","qty":100}]}
```

For `action="reconcile"`, supply `account_state` and `result` (the complete matching receipt). The CLI reads both fields from `audit.json`. An archived matching receipt can also be checked.

Both saved accounts and one-off simulations use the same price checks, fee arithmetic, cash and position checks, and cost basis calculation. A saved account applies dated fees and tracks sellable lots. A one-off simulation uses the fee model in the request. Both share each five-minute bar’s available volume across orders in submission order.

## Saved five-minute accounts

The default interval is `1D`. Choose `5m` at creation for a CNY account trading ordinary Shanghai or Shenzhen stocks. Tushare minute access is required. Only one active order symbol or one bound strategy symbol is supported. Strategies still produce daily instructions. After the close and data readiness delay, the ledger replays five-minute bars in sequence and records each fill with its time and fee. A manual order cannot use a bar that began before submission. Cancellation prevents subsequent fills. The bar volume is shared across outstanding orders. Unfilled quantities expire at the end of the session. NAV is daily. Missing minute data leaves settlement pending without a daily fallback.

The stateless `paper_trade` `action="simulate"` surface (Agent/MCP and
`vibe-trading paper simulate payload.json`) accepts historical dates for
reproducible research. Its single-market orders mode requires a single date.
Saved accounts enforce forward-only dates. The same stateless surface also
accepts the pt-v2.0 portfolio payload described under [Cross-market portfolio
steps](#cross-market-portfolio-steps-pt-v20).

## Strategy contract

Place a Python file under `<runtime_root>/strategies/`. The `SignalEngine` class
is required; `UNIVERSE` supplies symbols for cash-only accounts.

```python
UNIVERSE = ("AAPL.US",)

class SignalEngine:
    def generate_signals(self, ctx, trade_date):
        history = ctx.history("AAPL.US")
        if len(history) < 20 or ctx.account_state.positions:
            return []
        if history["close"].iloc[-1] > history["close"].iloc[-20:].mean():
            return [{"symbol": "AAPL.US", "side": "buy", "qty": 1}]
        return []
```

History contains **only dates strictly before execution**. For a one-off daily simulation, orders fill at the close. Its isolated process keeps the strategy instance across dates in that call and passes the updated ledger to each invocation. A strategy failure discards the whole simulation.

Saved accounts start an isolated invocation for each decision. Bind an order strategy with a declared `UNIVERSE` or a daily backtest with `SignalEngine.generate(frames)` returning one dated series per symbol. The shared executor validates the output before the account applies its sizing and execution rules. Both paths enforce source validation and timeouts.

## Five-minute cn_a steps

The simulation accepts `interval="5m"` for A-shares. One step covers exactly
one completed session and matches bar by bar against its 48 continuous
five-minute bars. The 09:30 label is the opening
call-auction print, single-priced on 4 of 5 probed days, and is excluded by
policy without an event. A label in 09:15-09:25 or from 14:57 up to but not
including 15:00 is an auction-window anomaly, excluded from matching and
reported as an `auction_window` event; the 15:00 label is a continuous bar.

A symbol with 5m rows but no continuous session bar on a calendar-open day is
`halted`: its position is valued at the last available close (carry-forward),
and an order on it is rejected `suspended` with one
`canceled_after_failed_match` row. A requested 5m symbol whose response carried
no row at all while its daily bar exists is a provider omission and returns
`PAPER_DATA_NOT_READY`, not a halt.

| Field | Values | Default | Meaning |
| --- | --- | --- | --- |
| `interval` | `1d`, `5m` | `1d` | `5m` is cn_a-only and accepts one date per step |
| `session` | `auto`, `cn_a` | `auto` | coherence selector only: `cn_a` requires `market="cn_a"` and does not change the day boundary |
| `path_model` | `bar_median`, `bar_close` | `bar_median` | reference price from each bar |
| `fill_model` | `all_or_none`, `volume_share` | `volume_share` | Allow partial fills across bars |
| `order_volume_ratio` | number in `(0, 1]` | `1.0` | Shared fraction of each bar with `volume_share` |

A market order can start filling at the first continuous bar whose gates pass. If a
buy is blocked at the upper price limit or a sell at the lower limit, it is
canceled immediately and cannot fill on a later bar even if the price reopens.
The result contains one `canceled_orders` entry with the existing
`canceled_after_failed_match` reason and a detail naming `limit_up` or
`limit_down`, plus a `price_limit` event; it is not a rejected order. A limit
order blocked by the price band instead stays open until it fills or expires at
the end of the session ([JoinQuant API guide, order processing](https://cdn.joinquant.com/help/img/JoinQuantAPI.pdf)).
The default daily pt-v1.1 contract is unchanged and
continues to report its established rejection reasons.

A resting limit follows JoinQuant's bar matching: a buy triggers only when
`bar.low < limit` (its 委托价 above the bar's low) and a sell only when
`bar.high > limit` (its 委托价 below the bar's high), and a triggered fill
executes at the order's 委托价 rather than the bar reference. Equality does not
fill, so a bar that only touches the limit leaves the order resting, and a limit
that never triggers is canceled at session end (15:00 on a complete session). On
the first bar with volume, an already-marketable reference (`ref < limit` for a
buy, `ref > limit` for a sell) fills at that strictly better price instead,
which wins over the 委托价 even when the bar also crosses.

For each symbol, market and limit orders share
`floor(bar volume × order_volume_ratio / lot) × lot` shares in submission order.
Only successful fills consume volume. A zero-volume bar never fills.
The public five-minute default is `volume_share`. Each partial fill pays its
own commission. Remaining shares can trade on later bars at those bars’ prices.
At session end unfilled market quantities receive `canceled_after_volume_cap`
and resting limits receive `canceled_after_failed_match`. With explicit
`all_or_none`, the full quantity must fit within one bar’s remaining volume.

A pt-v1.3 result adds `order_states`: one row per submitted order, in
submission order, with exactly `order_id`, `status`, `add_time`, `amount`,
`filled`, `price` and `side`. `add_time` is the cn_a session open
(`YYYY-MM-DDT09:30:00+08:00`), `amount` is the requested quantity, `filled` is
the executed quantity and `price` is `0.0` when nothing filled.

Inside the five-minute session (the daily path builds no order book), order
statuses use JoinQuant's `OrderStatus` vocabulary: `held` means fully filled
and terminal, `canceled` and `rejected` are also terminal, and `new`, `open`
and `pending_cancel` are not. JoinQuant's `filled` (partially filled, residual
still in `open_orders()`) is reachable under `fill_model="volume_share"`; with
the explicit all-or-none path it is not reached. A pt-v1.3 result exposes these
states in `order_states`; the daily path keeps them internal.

The matcher walks a shared chronological timeline across the supplied symbol
frames, so later proceeds cannot fund an earlier order. At a shared timestamp,
orders are evaluated in caller submission order, including the cash check;
there is no implicit sell-first priority. Each symbol tracks its own first
positive-volume bar for the better-price rule. This engine behavior does not
relax the public tool's single-symbol provider limit below.

The 5m leg uses Tushare `stk_mins` and is resolved separately from the daily
chain: Tencent's raw loader serves daily bars only. The measured provider limit
is one symbol per step (1 call/minute, 1 call/hour and 2 calls/day; a refused
call still consumes the daily budget), so a 5m step with two order symbols is
refused before any fetch. Split the orders across steps or use `interval="1d"`.
Orders mode derives the 5m universe from the order symbols; strategy mode
requires a non-empty `UNIVERSE` and refuses any order outside it. When no
5m-capable loader is configured, the step returns `PAPER_DATA_NOT_READY` naming
the loader instead of reading the daily source as a 5m source.

A step with `"orders": []` issues no `stk_mins` request. Its NAV comes from the
daily leg and follows the `interval="1d"` contract exactly: without the target
daily bar it returns the same `PAPER_DATA_NOT_READY`; with the target daily bar
it produces the NAV row from that day's closes.

The options below apply to a one-off simulation. Saved accounts use the ledger rules above.

Daily data supplies the prior close for price-limit bands and the final NAV.
The band and cash gates check the price the fill would execute at, so a 5m
market order is gated at its bar reference and a resting limit at its 委托价;
a limit order waits while its side is blocked by a price limit, while a blocked
market order is canceled immediately. Zero-volume bars cannot fill. Corporate
actions remain fail-closed.

## Caller cancellation (pt-v1.4)

The stateless 5m step can replay a caller's cancellation plan alongside its orders. A non-null `orders[].order_id` or `cancel_schedule` selects pt-v1.4. Missing or null fields keep v1.1/v1.2/v1.3 behavior; an explicit empty schedule selects v1.4 without requesting a cancellation. This is single-day, `market="cn_a"`, `interval="5m"`, orders-mode research only. Saved accounts and strategy mode do not accept this extension.

For example, a complete step payload can name an order and stop its future matching at 09:40:

```json
{
  "account_id": "research-example",
  "market": "cn_a",
  "account_state": {"cash": 100000, "positions": []},
  "from_date": "2026-10-20",
  "to_date": "2026-10-20",
  "interval": "5m",
  "fill_model": "volume_share",
  "order_volume_ratio": 0.1,
  "orders": [
    {"order_id": "entry-a", "symbol": "600519.SH", "side": "buy", "qty": 300, "limit": 10}
  ],
  "cancel_schedule": [
    {"order_id": "entry-a", "at": "2026-10-20T09:40:00+08:00"}
  ]
}
```

The prices and date above are illustrative, not a current quote or a recommendation. The usual market-data readiness and provider limits still apply. Pass the payload as `simulation` in the `simulate` action, or use `vibe-trading paper simulate replay.json`.

IDs are opaque, valid-Unicode strings of 1 to 128 characters; unpaired surrogate escapes are rejected before hashing or transport. Without an explicit ID, the existing lifecycle assigns `pt-<index>` in submission order. Duplicate IDs, including collisions between explicit and positional IDs, and unknown cancel targets are rejected before a provider is resolved or fetched. IDs belong to this batch; this is not a persistent platform order registry.

`at` must use the request date and the exact `YYYY-MM-DDTHH:MM:00+08:00` spelling. Accepted times lie on the five-minute grid from 09:30 through 11:30 or 13:00 through 15:00. Lunch, another date, an unspecified timezone, off-grid seconds and unknown schedule fields are invalid. Events execute chronologically; ties retain schedule input order, independently of order submission order. A missing or zero-volume bar does not erase a scheduled cancellation.

**Timing is a discrete model convention:** cancellation runs before matching at the same bar-end label. A 09:40 request prevents the model's 09:40 match; it does not establish that a real venue could cancel a fill already executed during the 09:35 to 09:40 interval. No intrabar queue, latency or exchange acknowledgement is simulated. The existing `request_cancel` state stops further matching as `pending_cancel`; `settle_day` confirms it as `canceled` at session end. Already executed shares and their fees remain booked. Repeated pending requests are idempotent. A request against `held`, `rejected` or already `canceled` returns a rejected cancel receipt without reversing the ledger or relabeling an existing price-limit or volume-cap cancel.

A v1.4 result always includes the existing seven-field `order_states` plus `cancel_results`. Each cancel receipt has `order_id`, `at`, `status`, `filled`, `remaining` and `reason`, describing the state at request time; final states are reported separately after settlement. `fills`, `rejected_orders` and `canceled_orders` also carry `order_id` so equal-symbol orders remain distinguishable. Caller-canceled residuals use the v1.4-only `canceled_by_caller` token. No frozen rejection or session-event vocabulary changes, and earlier result versions do not gain these keys.

The new model covers the supplied schedule in both `received_state_hash` and `engine_fingerprint`; an ID-only request covers an empty schedule. The state hash still excludes `orders`, including their IDs. It is state/model evidence, not a digest of every trading instruction. Error envelopes use the same schedule parser and omit the hash when its coverage is not computable. The old schemas, fixtures, fee defaults and `RULES_VERSION` remain unchanged.

## Cross-market portfolio steps (pt-v2.0)

The `paper_trade` tool's `action="simulate"` carries both request contracts in
`params.simulation`; the internal receipt tag remains `paper_trade_step`. The raw
`mode` selects one of two request contracts:

- **Single-market (default):** omit `mode`, or send `mode: "single"`. The
  pt-v1.1/v1.2/v1.3 contract above is unchanged.
- **Portfolio:** send `mode: "portfolio"` and `schema_version: "pt-v2.0"`.
  This branch has its own envelope and never inherits `market`,
  `account_state`, `from_date`, `to_date`, `strategy_path`, `volume_share`,
  `order_volume_ratio`, `path_model`, `session` or `fee_model`.

Both branches are stateless research simulations; the portfolio branch is not
available to saved accounts. The same payload works through the agent tool, the
MCP `paper_trade` tool (`action="simulate"`), `POST /api/paper-accounts` and
`vibe-trading paper simulate`.

Portfolio mode is one completed **daily** step for one `trade_date`.
`interval` is fixed to `"1d"` and `fill_model` to `"all_or_none"`; five-minute
bars, `volume_share`, strategy files, margin, shorting and broker orders are not
part of this mode. The request uses canonical fixed-point decimal strings (no
floats, exponents, `NaN` or `Infinity`) and integer whole-share quantities.

### Request contract

Required: `tool`, `schema_version`, `mode`, `account_id`, `base_currency`,
`trade_date`, `planning_at`, `valuation_at`, `interval`, `fill_model`,
`portfolio_state`, `sessions` and exactly one of `orders` / `target_weights`.

| Field | Meaning |
| --- | --- |
| `base_currency` | `CNY`, `HKD` or `USD`. Every bucket's NAV is translated to it through a declared direct FX pair. |
| `portfolio_state.buckets` | Isolated accounts. `bucket_id` is the caller's stable identifier and labels every order, target, fill, rejection, cancellation and `bucket_results` row. |
| `bucket.market` / `bucket.currency` | `cn_a`/`CNY`, `hk`/`HKD`, `us`/`USD`; a bucket, its positions, orders, targets and fee model must use that canonical currency. Non-HKD HK counters are rejected. |
| `sessions` | Exactly one caller-declared `{market, status, source, as_of}` for each bucket market. `status` is `open` or `closed`; the engine does not infer a holiday or override the declaration. |
| `fx_snapshots` | Direct pairs only: `1 unit of from == rate units of to`, identified by `rate_id`. The engine never inverts, triangulates, refreshes or caches a pair. |
| `fx_conversions` | Optional caller-declared pre-fill conversions. Each debits the named source bucket's **opening cash** and credits the target; a fill, another bucket or an earlier conversion's proceeds cannot fund it. |
| `orders` | Explicit orders `{order_id, bucket_id, symbol, currency, side, qty, limit?}`. The caller `order_id` is preserved as the public `plan_order_id`. |
| `target_weights` | Long-only `{bucket_id, symbol, currency, weight}` with a total at most `1`. Orders are sized from dated prior marks and whole-lot floored; residual cash stays in its own bucket. |
| `rebalance_band` | Target-weights only, default `"0"`. `0` rebalances every line; a line whose absolute current/target gap is within the band is skipped. |
| `benchmark` | Optional `{benchmark_id, start, end}`; each observation is `{observed_at, value, currency, rate_id?}`. `observed_at` is offset-aware, the end observation is dated `trade_date` and no later than `valuation_at`; a non-base currency names its own direct pair, checked against that observation. No default benchmark is inferred. |
| `sectors` | Optional `{bucket_id, symbol, sector}` rows; a position without one is reported under `unclassified`. |

`planning_at` must precede `valuation_at`; both are offset-aware ISO-8601
timestamps. An FX snapshot must not be later than the instant that uses it
(`planning_at` for conversions and target sizing, `valuation_at` for the final
valuation, each benchmark observation's `observed_at` for its translation). A
request with both `orders` and `target_weights`, or with neither, is
`INVALID_REQUEST`.

### Sessions, marks and valuation

For an **open** bucket the engine requires target-day bars and runs the daily
matcher. For a **closed** bucket it runs no matcher: held positions are valued
from dated prior marks strictly before `trade_date`, and the success document
includes a `"<bucket_id>: market closed; valued at prior marks (no matcher
run)"` warning. An order or a nonzero target on a closed bucket is rejected
`required_bucket_closed`. For `cn_a`, the declared status must agree with the
snapshot trading calendar.

Every bucket's planning NAV uses marks strictly before `trade_date`; equity
targets are sized from those marks. Fills are booked at the target-day close,
so realized weights after a fill can differ from the target or planned weight;
the document does not claim exact post-trade weights. Open buckets are valued at
their target-day closes and closed buckets at their dated prior marks. A
bucket's `nav_base` is its reported local NAV translated through its direct
`fx_rate_id`; the exact bridge retains its rounding residual.

### Analytics

Every new success document carries an optional `analytics` object; documents
created before this field existed remain valid without it. The object reports
the base-currency NAV bridge (`cash_base + position_value_base + valuation_rounding
= nav_base`), the exact `Σ cash×fx + Σ qty×price×fx` value and its rounding
residual, per-currency and per-market exposure, top-1/top-5/HHI concentration
over position value divided by NAV, and caller-sector exposure. Sector values
sum to `position_value_base`; a held position without a caller sector is placed
in the explicit `unclassified` bucket. Every cash, position, conversion,
bucket, currency, market and sector value carries its dated mark and/or direct
FX `rate_id`, `as_of` and `source`. A missing valuation mark or direct FX pair
is a declared error, never an inferred price or currency.

A caller may also declare one `benchmark` with dated `start` and `end`
observations. Each observation names a positive level, its currency and, when
the currency differs from `base_currency`, the `rate_id` of its own direct pair
to the base currency; the engine never inverts, triangulates, interpolates or
fetches a rate. The object reports the one-day `benchmark_return`, the
portfolio's own one-day return from prior planning marks to the reported NAV,
and `deviation = portfolio_return - benchmark_return`, with the exact values and
both observations' translated levels. The reported start NAV is the ledger's
bucket-reported sum; `portfolio_start_rounding_residual` is
`exact_start_nav_base - reported_start_nav_base`, so
`reported_start_nav_base + portfolio_start_rounding_residual =
exact_start_nav_base` even when the exact total would round to a different
cent. The end observation must follow the start,
be dated the trade date and be no more than one day before `valuation_at`;
missing, naive, reversed, future, stale or currency-mismatched observations are
declared errors. With no caller benchmark the document carries an explicit
`benchmark: null`; there is no default index.

The same `analytics` object also carries an optional one-day `attribution`
document. It is a pure Decimal bridge from the actual opening ledger at strictly
prior planning marks and planning FX through settled conversions and every
execution fill to the ending ledger at the valuation marks and FX:

```
NAV_end_exact - NAV_start_exact
  = sum(position_contribution)
  + sum(cash_fx_effects)
  + conversion_effects
  + fee_effects
  + rounding_residual
```

Each symbol row splits into a market (mark and trade-cash) part and a currency
(FX revaluation of the opening local value) part; market and currency roll-ups
repeat the full view. Conversion rows keep the source debit, target credit,
converted amount and the explicit rounding loss. Fee rows are negative base
effects. Execution rows compare each fill's exact quantity × price with the
execution adapter's two-decimal cash notional, so the final residual is the
computed cash-rounding amount, never a fitted plug. Missing inputs, mutated
fills, conversions or marks, a nonzero unexplained residual, or a cross-bucket
identity error produce field-level `reconciliation.issues` and
`reconciled: false`; a step does not publish a success document in that state.
`not_verified` records that caller marks and the prepared execution snapshot are
not independently re-fetched and that this is not a broker audit.

The weight tie-out publishes each instrument's caller `target_weight` (when a
target plan supplied one), the order plan's `planned_weight`, the end-ledger
`realized_weight`, and the `lot_gap` (planned minus target), `price_gap`
(planning marks to end marks/FX), `reject_gap` (planned to realized quantity) and
a portfolio `cash_gap`. Their sum plus `valuation_rounding_weight` equals the
declared `weight_rounding_residual` within
`weight_rounding_tolerance`; targets remain caller declarations and are not
promised exact executions. A document created before this field existed remains
valid without `attribution`. Brinson allocation/selection/interaction, sector
attribution and multi-day period attribution remain out of scope; the published
scope is exactly one day.

### Example: explicit orders, conversion and a closed market

<!-- pt-v2.0-request: explicit-orders -->
```json
{
  "tool": "paper_trade_step",
  "schema_version": "pt-v2.0",
  "mode": "portfolio",
  "account_id": "portfolio-cross-market-01",
  "base_currency": "USD",
  "trade_date": "2026-11-13",
  "planning_at": "2026-11-13T12:00:00+00:00",
  "valuation_at": "2026-11-13T21:00:00+00:00",
  "interval": "1d",
  "fill_model": "all_or_none",
  "portfolio_state": {
    "buckets": [
      {
        "bucket_id": "cn",
        "market": "cn_a",
        "currency": "CNY",
        "cash": "100000.00",
        "positions": [
          {"symbol": "600519.SH", "qty": 100, "avg_cost": "1400.00", "currency": "CNY"}
        ]
      },
      {
        "bucket_id": "hk",
        "market": "hk",
        "currency": "HKD",
        "cash": "50000.00",
        "positions": [
          {"symbol": "00700.HK", "qty": 100, "avg_cost": "300.00", "currency": "HKD"}
        ],
        "fee_model": {
          "currency": "HKD",
          "parameters": {"commission_rate": "0.0003"}
        }
      },
      {
        "bucket_id": "us",
        "market": "us",
        "currency": "USD",
        "cash": "25000.00",
        "positions": []
      }
    ]
  },
  "sessions": [
    {"market": "cn_a", "status": "open", "source": "caller-calendar", "as_of": "2026-11-13T01:00:00+00:00"},
    {"market": "hk", "status": "closed", "source": "caller-calendar", "as_of": "2026-11-13T01:00:00+00:00"},
    {"market": "us", "status": "open", "source": "caller-calendar", "as_of": "2026-11-13T01:00:00+00:00"}
  ],
  "fx_snapshots": [
    {"rate_id": "cny-usd-fix", "from": "CNY", "to": "USD", "rate": "0.14", "as_of": "2026-11-13T11:00:00+00:00", "source": "caller-fix"},
    {"rate_id": "hkd-usd-fix", "from": "HKD", "to": "USD", "rate": "0.128", "as_of": "2026-11-13T11:00:00+00:00", "source": "caller-fix"}
  ],
  "fx_conversions": [
    {"rate_id": "cny-usd-fix", "from_bucket_id": "cn", "to_bucket_id": "us", "amount": "1000.00"}
  ],
  "orders": [
    {"order_id": "cn-buy-1", "bucket_id": "cn", "symbol": "600519.SH", "currency": "CNY", "side": "buy", "qty": 100},
    {"order_id": "us-buy-1", "bucket_id": "us", "symbol": "AAPL.US", "currency": "USD", "side": "buy", "qty": 10}
  ]
}
```

In this example `cn` and `us` are open and receive orders. `hk` is declared
closed, so it receives no order and is carried at its prior close. The declared
conversion moves CNY opening cash to the USD bucket before planning; it cannot
be funded by either fill.

### Example: target weights

<!-- pt-v2.0-request: target-weights -->
```json
{
  "tool": "paper_trade_step",
  "schema_version": "pt-v2.0",
  "mode": "portfolio",
  "account_id": "portfolio-target-weights-01",
  "base_currency": "USD",
  "trade_date": "2026-11-13",
  "planning_at": "2026-11-13T12:00:00+00:00",
  "valuation_at": "2026-11-13T21:00:00+00:00",
  "interval": "1d",
  "fill_model": "all_or_none",
  "portfolio_state": {
    "buckets": [
      {
        "bucket_id": "cn",
        "market": "cn_a",
        "currency": "CNY",
        "cash": "100000.00",
        "positions": [
          {"symbol": "600519.SH", "qty": 100, "avg_cost": "1400.00", "currency": "CNY"}
        ]
      },
      {
        "bucket_id": "us",
        "market": "us",
        "currency": "USD",
        "cash": "25000.00",
        "positions": []
      }
    ]
  },
  "sessions": [
    {"market": "cn_a", "status": "open", "source": "caller-calendar", "as_of": "2026-11-13T01:00:00+00:00"},
    {"market": "us", "status": "open", "source": "caller-calendar", "as_of": "2026-11-13T01:00:00+00:00"}
  ],
  "fx_snapshots": [
    {"rate_id": "cny-usd-fix", "from": "CNY", "to": "USD", "rate": "0.14", "as_of": "2026-11-13T11:00:00+00:00", "source": "caller-fix"}
  ],
  "target_weights": [
    {"bucket_id": "cn", "symbol": "600519.SH", "currency": "CNY", "weight": "0.00"},
    {"bucket_id": "us", "symbol": "AAPL.US", "currency": "USD", "weight": "0.20"}
  ],
  "rebalance_band": "0.01"
}
```

Generated target-weight order IDs in subsequent fill/reject/cancel rows are
deterministic: `pt2-YYYYMMDD-<bucket_id>-<side>-<symbol>`; explicit order
outcomes keep the caller's `order_id`. `plan.kind` is `"orders"` or
`"target_weights"`.

### Result and errors

A success document contains `status`, `tool`, `schema_version`, `mode`,
`account_id`, `base_currency`, `trade_date`, `planning_at`, `valuation_at`,
`opening_portfolio`, `post_conversion_portfolio`, `end_portfolio`, `sessions`,
`conversions`, `plan`, `bucket_results`, `fills`, `rejected_orders`,
`canceled_orders`, `warnings`, `errors`, `complete` and `hashes`. Every planned
order has exactly one terminal fill/reject/cancel row linked by `bucket_id` and
`plan_order_id`; any rejection or cancellation sets `complete: false`. `hashes`
contains exactly `plan_hash`, `planning_data_hash`,
`execution_data_fingerprint` and `document_hash`, each 64 lowercase hex.

The in-process `run_portfolio_step` returns a `PortfolioStepResult`: its public
`document` is the result above, while its internal `order_plan` is only the
linkage source used to verify that every outcome matches a plan line. No
`order_plan` field is part of the public document.

`INVALID_REQUEST` and `PAPER_DATA_NOT_READY` are in-band JSON envelopes, never a
partial ledger or fill list. An `INTERNAL` engine fault or any unexpected
exception is not in-band: it propagates to the caller as a transport error.

```json
{"status":"error","tool":"paper_trade_step","schema_version":"pt-v2.0","mode":"portfolio","account_id":"portfolio-cross-market-01","code":"INVALID_REQUEST","error":{"reason":"required_bucket_closed","path":"sessions.hk.status","detail":"...; input_sha256=<64 lowercase hex>","bucket_id":"hk"}}
```

`code` is `INVALID_REQUEST` or `PAPER_DATA_NOT_READY`. `error` holds `reason`,
`path`, `detail` and an optional `bucket_id`. The pt-v2.0 wire serializer
appends the raw-request digest to `error.detail` as
`; input_sha256=<64 lowercase hex>`; an empty message falls back to the error
reason before the suffix. It is not a top-level field, and the error envelope
has no `hashes`, `fills` or `end_portfolio`. A legacy single-market error keeps
its existing envelope (`received_state_hash` where computable).

### Current portfolio limits

- **One day, one mode.** `1d` + `all_or_none` only; no `5m`, `volume_share`,
  strategy execution, multi-day period attribution, compounding across dates,
  margin, shorting or broker support.
- **Portfolio reconcile is document-internal.** `paper_trade` `action="reconcile"`
  dispatches `mode: "portfolio"` / `schema_version: "pt-v2.0"` documents to its
  bucket replay and lists every caller mark, FX snapshot and hash it did not
  independently recompute in `not_verified`. It does not fetch a market price,
  verify a broker fill or claim live-account agreement.
- **Analytics are single-day valuation evidence.** `sectors` produce caller
  sector exposure with an explicit `unclassified` bucket, and the document
  reports NAV, exposure, concentration, an optional caller benchmark with its
  one-day return and deviation, and the optional one-day contribution/weight
  attribution above. There is no default benchmark and no Brinson
  allocation/selection, sector attribution or multi-day period attribution.
- **No saved account or UI.** Portfolio mode is stateless. Saved paper accounts,
  the Web page, persistence and portfolio history remain daily single-market
  surfaces only.
- **Caller-supplied data only.** Sessions, prior marks, FX snapshots, opens and
  closes are declared or loaded through the existing daily data path; the
  portfolio branch does not infer holidays, fetch live FX, or convert a market
  currency for you.
- **HK counters must be HKD.** A non-HKD HK bucket, position, target, order or
  fee counter is rejected; other markets use their one canonical currency.
- **cn_a price bands reuse the single-market limits/ST seam.** Each cn_a
  bucket runs through the legacy daily engine with the same
  connector-conditional limits client as the single-market path. When the
  shared ClickHouse connector is available, bands are table-first: the
  `stk_limit` row for the symbol-day when present, otherwise the board-ratio
  heuristic on the prior close, with the `stk_st_daily` flag narrowing a
  main-board ST name to ±5%. Without a reachable connector (including the
  offline default), the frozen board-ratio heuristic applies on the prior
  close (main board 10%, ChiNext/STAR 20%, BSE 30%) and no ST status is
  detected. The limit provenance tokens (`limits:stk_limit`,
  `st:stk_st_daily`, `limits:heuristic`) are recorded engine-internally on
  `MatchOutcome`; they are not part of the pt-v2.0 document.

## JoinQuant parity

Reference: the official JoinQuant API guide,
<https://cdn.joinquant.com/help/img/JoinQuantAPI.pdf>, sections `订单处理`
(order handling) and `OrderStatus`, pp. 12-13. "Our reading" below marks
behavior inferred from that material, not a verbatim quote.

| Area | JoinQuant | This engine (pt-v1.3) | Status |
| --- | --- | --- | --- |
| Request surface | `order_volume_ratio` limits participation | Five-minute simulations default to `volume_share` | Shared across orders |
| Default ratio | The cited 2018 PDF states no default; its example uses 0.25, and live JoinQuant docs may state 0.25 | `1.0`, meaning no reduction; an absent field and an explicit `null` both mean 1.0 | Deliberate opt-in default, not an official default |
| Domain | A ratio is a positive share of volume | `0 < r <= 1`; `0`, negatives, `NaN`, `Infinity`, booleans and strings are rejected | Stricter, fail-closed |
| Cap basis | Each order is limited independently by its own ratio | Orders share one lot-rounded cap for each symbol and bar | Intentional difference |
| Market order | A market order completes against available session volume | Each fill uses the current bar’s price and remaining volume | Intentional difference |
| Limit order | A buy fills when `委托价 > bar 的最低价`, a sell when `委托价 < bar 的最高价`, and `成交价为委托价`; an unfinished order is canceled at day end | Strict `bar.low < limit` for a buy and `bar.high > limit` for a sell; equality rests; a triggered fill executes at its 委托价; the residual rests and is canceled at session end (`canceled_after_failed_match`); on the first bar with volume, an already-marketable reference may fill better | Aligned, strict equality |
| Status names | `filled = 1` means "订单未完成, 部分成交"; `held = 4` means "订单完成, 全部成交" | `filled` is a partial that stays active; `held` is a full fill and terminal; `canceled` and `rejected` are terminal; `new`, `open` and `pending_cancel` are not emitted | Aligned |
| Order state | `OrderStatus` exposes the order's status, amount, filled quantity, price and side | `order_states` has exactly `order_id`, `status`, `add_time`, `amount`, `filled`, `price`, `side`, in submission order; `add_time` is `YYYY-MM-DDT09:30:00+08:00`; `price` is `0.0` when unfilled | Aligned shape, pinned time |
| Session volume | JoinQuant matches within its served trading session | Matching uses the served continuous session: the 09:30 opening call-auction print is excluded (single-priced on 4 of 5 probed days), and a short session caps at its served volume with an `N/48` warning; a zero-volume session is a halt | Disclosed source boundary |

The exact quoted basis is:

- `OrderStatus`: `filled = 1`, "订单未完成, 部分成交"; `held = 4`,
  "订单完成, 全部成交, Order.filled 等于 Order.amount".
- 订单处理: buy `委托价 > bar 的最低价`, sell `委托价 < bar 的最高价`,
  `成交价为委托价`; `一天结束后, 所有未完成的订单会被取消`.
- `set_option('order_volume_ratio')`: the option limits each order
  independently; the cited PDF gives `0.25` in its example and states no
  default.



### Compatibility and rule versioning

Stored results retain their original rule version and fingerprint. New five-minute matches use `pt-rules-v6` for shared bar liquidity. The fingerprint includes `order_volume_ratio` for a
`volume_share` call, so archived results retain the rule set that produced
them.

### Parity backlog

Four platform gaps remain, plus one disclosed fee divergence:

1. **Slippage.** No spread, market impact, latency or queue-position model; a
   fill uses the bar reference or the 委托价.
2. **Interactive cancel/replace.** v1.4 accepts a predeclared cancel schedule, not new requests during a running session. There is no replace, TIF or interactive cancel API.
3. **Platform-generated order IDs.** Default IDs remain `pt-0`, `pt-1`, ...; v1.4 also honours caller IDs. Neither is a persistent platform-wide order registry.
4. **Venue `pending_cancel`.** v1.4 exposes the model's pending state in `cancel_results` and confirms it through day-end settlement. It does not model a real venue acknowledgement or an observable live pending interval.

Disclosed fee divergence: the cited PDF charges one commission per completed
order, while this engine books and charges every fill separately, so a two-fill
order pays two minimum commissions. The per-fill charge keeps cash and position
accounting exact. Under `fill_model="volume_share"`, a sell is rejected
`insufficient_cash` before booking when its quantized notional minus that fill's
fee would make cash negative; projected cash exactly zero is allowed. Legacy
`all_or_none` behavior is unchanged.

## Independent ledger reconciliation (single-market and pt-v2.0 portfolio)

The `reconcile` action of `paper_trade` accepts the initial
`{cash, positions}` ledger and a successful simulation document. It
replays the returned fills with Decimal arithmetic, independently checks the
per-fill fee schedule, cash, position quantities and fee-exclusive average
costs, cn_a T+1 availability, `end_state`, and each NAV row's cash and
`nav = cash + position_value` identity. A valid result with discrepancies returns
`reconciled: false` and field-level issues; malformed input returns a stable
JSON error envelope.

The `account_state` argument accepts two shapes with no signature change:

- **Legacy single-market:** the initial `{cash, positions}` ledger for a
  successful single-market simulation document.
- **Portfolio:** the opening `portfolio_state` object
  `{buckets:[{bucket_id, market, currency, cash, positions, fee_model?}]}` for a
  successful pt-v2.0 portfolio document (`mode="portfolio"` +
  `schema_version="pt-v2.0"`). This is the same object the step request
  accepted, not the full request and not a dummy single-market ledger.

A cash-only NAV row must have zero `position_value`. Reconciliation uses holdings
at the close of each NAV date, including dates between liquidation and reopening.
A position fully sold by the replay must be absent from `end_state.positions`.
A nonzero residual is a quantity mismatch even if the symbol appeared in the
initial ledger; an explicit zero-quantity ending row is reported separately.

Dispatch is exact: only a result declaring `tool: "paper_trade_step"` or
`"paper_trade"` (the MCP/service surface rewrites the receipt tag on success),
`mode: "portfolio"` and `schema_version: "pt-v2.0"` takes the portfolio path.
Every other document follows the legacy function unchanged, including its
scalar `account_state` path, output bytes and error behavior. No new tool or MCP
argument is added.

The legacy replay checks the per-fill fee schedule, cash, position quantities
and fee-exclusive average costs, cn_a T+1 availability, `end_state`, and each
NAV row's cash and `nav = cash + position_value` identity. A valid result with
discrepancies returns `reconciled: false` and field-level issues; malformed
input returns a stable JSON error envelope.

For a portfolio document the replay reconstructs, with Decimal arithmetic:

- each bucket's opening cash and positions, compared field by field with the
  caller-supplied opening `portfolio_state`;
- pre-fill conversions from the published `analytics.conversion_rows` rates,
  including the opening-cash-only debit, quantized target credit and rounding
  residual;
- the plan's `order_id`/`plan_order_id` linkage, one terminal fill, reject or
  cancel per planned order, generated target-weight ids, and duplicate fill or
  duplicate plan order detection;
- every fill's bucket, currency, date, quantity, price, independently
  recalculated fee, cash effect and fee-exclusive average cost, ending cash and
  positions;
- bucket result rows (`cash`, `position_value`, `nav_base`) and the analytics
  NAV bridge built from the published cash rows, marked position rows, direct
  FX rates and explicit rounding terms;
- currency, market, sector and concentration exposures, each recomputed from
  position rows and NAV;
- the one-day attribution NAV identity, contribution/FX/fee/conversion rows,
  expected versus published rounding residual, and weight tie-out. A nonzero
  unexplained residual is an issue; it is never fitted away.

`reconciled: true` means the document's own arithmetic is internally
consistent. Caller valuation marks, direct FX snapshots, target declarations
and the four provenance hashes were not independently re-fetched or recomputed,
so they are listed in `not_verified`, together with the fact that this is not a
broker, venue or live-account audit.

A position fully sold by the replay must be absent from `end_state.positions`
(legacy) or from the ending bucket (portfolio). A nonzero residual is a
quantity mismatch even if the symbol appeared in the opening ledger; an
explicit zero-quantity ending row is reported separately.

This is a ledger and document-arithmetic audit, not a second market replay. For
legacy documents the step does not contain the bars behind `position_value`, so
that market value is not recomputed. `received_state_hash`, `engine_fingerprint`
and the portfolio `plan_hash`/`planning_data_hash`/`execution_data_fingerprint`/
`document_hash` are not recomputed either. Legacy duplicate fills cannot be
detected without stable order ids; portfolio fills are linked by
`plan_order_id` and duplicates are rejected. These limits are listed in
`not_verified`. The tool fetches no data, reads no broker state and writes
nothing.

## Known limits

- **Portfolio mode is a separate, single-day contract.** It has no Brinson
  allocation/selection, sector or multi-day attribution, saved account, UI,
  persistence, 5m, volume-share, margin/shorting or broker support.
  `paper_trade` `action="reconcile"` audits the document's ledger, NAV, exposure
  and one-day attribution arithmetic offline; it does not verify a broker fill or
  re-fetch caller marks. Its one-day contribution and weight-gap attribution is
  documented under [Cross-market portfolio
  steps](#cross-market-portfolio-steps-pt-v20).
- **Zero-calendar markets (HK/US).** A mid-range candidate weekday with no bar
  for any symbol is inferred closed: the day is recorded as
  `market_closed_inferred` with a warning, no NAV row is produced for it, its
  orders are rejected `suspended` and positions carry the last available close
  forward. An all-market zero bar
  on the target day is `PAPER_DATA_NOT_READY` (retryable), because a provider
  outage looks identical; a saved-account advance then returns `committed:
  false` and leaves the account unchanged, since a result with an empty
  `nav_series` is never committed. A single-symbol zero bar on a day another
  symbol traded is `suspended` with carry-forward valuation.
- **5m payload integrity.** A zero-volume 48-bar session is a halt: the day is
  dropped with a warning, orders are rejected `suspended` and positions are
  valued at the last available close. Off-grid continuous labels (for example a
  1m payload served as 5m) and continuous bars that are all NaN are provider
  faults, so the step returns `PAPER_DATA_NOT_READY` instead of a session.
- **The provider's bar count is authoritative.** There is no 48-bar gate: a
  session assembled from fewer bars still fills, and the `N/48 continuous bars`
  warning is returned in the step's `warnings`. Run a same-day step only after
  the session has settled, or the step prices a partial-session bar.
- **5m halt detection needs 5m evidence.** A requested 5m symbol with no row at
  all while its daily bar exists is a provider omission and returns
  `PAPER_DATA_NOT_READY`. A symbol that produced any 5m row (the 09:30 auction
  print counts) but no continuous session is `halted`, not data-not-ready.
- **5m strategy UNIVERSE is strict.** An order on a position outside the
  declared `UNIVERSE` fails the whole call, so such a position cannot be reduced
  by a 5m strategy step; use the 1d step for that.
- **Matching changes are versioned.** `pt-rules-v6` shares bar volume across orders.
  `pt-rules-v5` used independent caps. `pt-rules-v4` identifies chronological
  matching across symbols and submission order at shared timestamps.
  `pt-rules-v3` identified the immediate price-limit market cancellation;
  `pt-rules-v2` identified the corrected
  full/partial order statuses and 5m limit-fill rules. Each rule version has a
  different engine fingerprint even with identical bars and model settings;
  archived results retain their original version.

## Data and model limits

Execution requires raw prices. Tencent's unadjusted endpoint serves A-shares/HK;
raw-capable providers such as Sina serve US stocks. These paths are separate
from adjusted backtest feeds. Adjusted/unknown price calibers are rejected.
A-shares also require an available, complete ClickHouse trading calendar;
missing dates return `PAPER_DATA_NOT_READY`, not guessed holidays. ClickHouse
historical bars retain priority on overlapping dates.

Price/volume ratios cannot establish a split. Split-like discontinuities return
`PAPER_DATA_NOT_READY` without multiplying holdings. Other unresolved
discontinuities reject affected orders and disclose the issue. Automatic action
reconciliation and cash dividends are not implemented. NAV is not total return.
A-shares are included in the raw-price discontinuity checks.

Daily fills are all-or-none. Five-minute fills share each bar’s volume as described above. HK lot fallback is disclosed. A daily bar flagged for
invalid OHLC is excluded from fills, position valuation and the A-share
heuristic price-limit reference. Valuation uses the latest eligible close on
or before the valuation day, falling back to average cost with a warning.
Heuristic bands use an eligible close strictly before the matching day.
When a rejected row has a positive finite close, the bar fingerprint also
covers its date and replacement close (or the absence of one).
This is not broker-execution simulation. Settlement, margin and options in
#1938 remain follow-up work; cross-market portfolio steps are documented
above with their own limits.


## Personal strategies

Open `/paper-trading?personal` to inspect learned versions and review windows. Give the agent the full file in chat, or use `GET` and `POST /api/personal-strategies`.
Use a single account and market. Upload a complete CSV with
`datetime,symbol,side,qty,price,fee` (include zero fees explicitly), opening
cash in the market currency and a completed session through which all activity
is covered. Include losses, starting positions (`--initial`) and signed external
cash flows (`--flows '{"2025-04-01":5000}'`) where applicable. Reimport the full
history with the same `--source-id` to extend coverage. Reconcile past changes
before starting a new segment. Portfolio snapshots can cross-check balances.

```bash
vibe-trading paper import --journal-path uploads/trades.csv --cash 100000 --through 2026-09-30
vibe-trading paper strategies
vibe-trading paper review --source-id SOURCE --version VERSION
vibe-trading paper backtest --source-id SOURCE --version VERSION --robustness
vibe-trading paper backtest --source-id SOURCE --version VERSION --target 00700.HK 00005.HK --hk-lot-sizes '{"00700.HK":100,"00005.HK":400}' --cash 1000000
vibe-trading paper track --source-id SOURCE --version VERSION --label 'Forward' --request-id forward-1
vibe-trading paper settle ACCOUNT_ID
vibe-trading paper compare ACCOUNT_ID
vibe-trading paper switch ACCOUNT_ID --version NEXT_VERSION
vibe-trading paper stop ACCOUNT_ID
```

Check the example lots against the target venue before use. A target pool must
have been available at evaluation time. A transfer creates a separate run for
ordinary simulation. Personal backtests, matched replay and forward settlement
use the same ledger, native share units and ex-date corporate actions. Dividend
coverage depends on the source. With robustness enabled, a target-weight
reference is available when the test period has no corporate events. Inspect
`artifacts/skipped.json` for desired allocations below one trading unit.
Matching consumes each observed and simulated entry once within three trading
sessions on either side. Precision uses simulated entries as denominator.
Recall uses recorded entries. F1 is their harmonic mean. Holdout windows can overlap and must not be compounded.

Only accepted personal versions can start tracking. Check the latest cash and
inventory before activation. A backtest is optional. Use a stable request ID for
retries. Settlement is explicit and can require multiple passes. Comparison
waits for a shared close and reports the shadow return minus the source return
in percentage points. The closing equity gap in account currency includes
fee savings, overlapping execution price differences, unmatched trade cash,
closing position values, dividend differences and cash for fractional shares.
Read the cash and position terms together. The residual retains any remaining
difference, including rounding. See the [portfolio guide](../../../guides/portfolio-and-brokers.md).
Stopping preserves history. Legacy shadow reports remain historical research.

For an ordinary manual account, queue an explicit conversion with
`vibe-trading paper fx ACCOUNT_ID --from-ccy USD --to-ccy HKD --cash 1000`.
Each managed account has one market and settlement currency. To track a
multi-market portfolio, import and start separate independently funded accounts.
Settle each, then run
`vibe-trading paper combine --account-ids US_ID HK_ID --base-currency USD`.
The combined view uses common local session dates, with separate closing clocks
and a common USD cross dated at least two calendar days earlier. A missing
rate or an intervening flow on a non-common date breaks the series. No shared
buying power, automatic conversions or order routing are implied.

Add `--transfers '{"2026-01-02":{"MSFT.US":5}}'` to an import for settled
pre-open share movements. Negative quantities withdraw shares. The previous
close values both legs and acts as entry basis for incoming shares. Use only
for transfers matching that convention. Do not also count their value as cash.
An incompatible market, unknown holding, insufficient deliverable quantity,
same-day corporate event or late change requires reconciliation.
To correct earlier history, import the complete corrected export with
`--source-id SOURCE --reconcile-from LATEST_VERSION`. This forks the source.
Stop the previous account and verify the new opening preview before tracking.
Original history remains intact. A fork cannot be combined with its parent.
