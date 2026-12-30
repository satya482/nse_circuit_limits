> ⚠️ **Disclaimer:** I am not a SEBI registered investment advisor. All content is for educational and informational purposes only and does not constitute investment advice. Please consult a SEBI registered investment advisor before making any investment decisions. Investments in securities market are subject to market risks, read all related documents carefully before investing.

# OCI TradingView to Dhan Webhook Implementation Plan

> **For agentic workers:** Use the available `executing-plans` skill, or `subagent-driven-development` when delegating. Track the checkboxes below. This is the user's requested handoff plan; application code and cloud resources have not been created.

**Goal:** Receive TradingView alerts on an OCI-hosted application, validate them, and execute explicitly selected CNC or MTF equity orders in the user's own Dhan account, with durable records and recovery from uncertain broker responses.

**Architecture:** One paid, on-demand Ubuntu VM in OCI Mumbai runs Caddy, a FastAPI receiver, one execution worker, and PostgreSQL. TradingView reaches HTTPS on a stable domain; the worker calls Dhan from a reserved IPv4. PostgreSQL stores the inbox, execution intent, audit records, profiles, and worker ownership; no Redis or separate queue is needed initially.

**Tech stack:** Ubuntu 24.04 LTS x86_64, Python 3.12 virtual environment, FastAPI, Uvicorn, Pydantic, HTTPX, Psycopg 3, PostgreSQL, Caddy, systemd, pytest, OCI Resource Scheduler. Verify and pin supported dependency versions during implementation. Use the Dhan REST API behind a narrow adapter; do not couple the business logic to SDK response shapes.

## 1. Accepted scope and boundaries

- User has created an OCI account. Region, account plan, VM, domain, keys and credentials are not yet verified.
- Hosting target: Mumbai (`ap-mumbai-1`), `VM.Standard.E4.Flex`, 1 OCPU / 4 GB, 50 GB balanced boot disk, on-demand capacity, reserved IPv4. If unavailable, report the exact capacity or quota error; do not purchase another shape silently.
- Availability target: app ready Monday-Friday at 08:00 IST, running until 18:00 IST. Boot at 07:55 IST; graceful drain before stopping at 18:00. This costs slightly more than exactly 220 monthly runtime hours.
- Initial trading scope: own account, NSE ordinary cash equities, long entries and long exits, CNC and MTF. Intraday, short selling, derivatives, multi-account trading, baskets, pyramiding, automated liquidation and product conversion are excluded from the initial release.
- "MTF" is a product type, separate from LIMIT/MARKET execution. Never use `MARGIN` as a substitute for `MTF`.
- Baseline execution is explicit LIMIT / DAY, whole positive share quantities, no automatic repricing. MARKET, stop orders and persistent protective orders require a separate validated policy.
- Application availability is not permission to trade from 08:00 to 18:00. Initially permit submissions only during the current verified normal NSE equity session, default 09:15-15:30 IST, with holiday and special-session checks. Fail closed when session status is uncertain.
- Holdings may remain overnight. Worker shutdown does not request sale, square-off or cancellation. Risk protection that must work outside app uptime needs a separately verified broker-native arrangement before live release.
- Initial app is a single VM and a single active worker, not a highly available service. Backups and broker reconciliation support recovery; they cannot guarantee no missed signals.
- No app code, cloud provisioning, paid upgrades, DNS changes, publication, live orders, or automated schedule has been performed by this planning task.

## 2. Repository and authorization contract

- First read `AGENTS.md`, `HANDOFF.md`, and `CLAUDE.md`; record `git status --short` before edits. Preserve unrelated work, especially caches, data manifests, and Pine edits.
- Keep this service isolated from existing scanner runners, their dependencies, scheduled tasks, database and credentials. Do not install web-service dependencies into the scanner environment.
- Proposed app location is `services/dhan_webhook/`. Recheck for conflicting paths before creating it. Development may use an isolated worktree; deployment must copy only reviewed service files.
- All new Markdown/HTML must contain `SEBI registered`; generated docs/pages must use repository `disclaimer.py` constants. A deployed standalone package must carry an identical disclaimer constant without depending on the scanner repository at runtime.
- Never commit secrets, keys, tokens, databases, logs, backups or raw account responses. Extend `.gitignore` narrowly if needed; never print secret-bearing environment files.
- User authorized planning and multi-agent design/build in this conversation. The next session may implement and test locally. Obtain explicit authorization for paid account upgrades, provisioning billable resources, public deployment and live-order canaries before performing those actions. Do not interpret this handoff as live-trading activation.
- Commit only task-owned files when authorized; repository commits use `git commit --no-verify`. Do not push without publication authorization. Keep HANDOFF.md current.

## 3. Decisions and inputs to collect

Continue independent local implementation with dry-run defaults while collecting these inputs; do not invent trading limits or enable live orders in their absence.

| Input | Required before | Default until confirmed |
|---|---|---|
| OCI tenancy region, trial/PAYG status, available shape and price | Provisioning | No resources created |
| Domain/subdomain and DNS control | HTTPS deployment | Local tests only |
| SSH public key and approved admin source IP | VM access | Private key remains with user |
| Actual existing TradingView alert/Pine message | Final alert integration | Synthetic schema examples only |
| CNC + MTF versus also intraday | Scope expansion | CNC + MTF only |
| Approved symbols and per-profile product | Live readiness | Empty live allowlist |
| Shares per trade, per-order gross value, total exposure, daily order cap | Live readiness | Live disabled |
| Limit-price source, acceptable price deviation, pending-order handling | Live readiness | No order without explicit limit price |
| Entry/exit signal expiry | Live readiness | Dry-run example: 60 seconds for both |
| Manual approval versus automatic live execution | Live readiness | Dry run; no live sends |
| Dhan client ID, token/auth flow, MTF consent, sale authorization | Broker integration | Fake broker |
| Broker-native protection and manual exit policy for overnight holdings | Live readiness | Live disabled |
| Notification destination, if desired | Notifications | Console/private audit UI only |

Never ask the user to paste API tokens, private keys, PINs or TOTP seeds into chat. Enter them through approved secret configuration on the target machine.

## 4. OCI setup runbook

### Task 1: Account, network and cost controls

- [ ] Confirm Mumbai is selectable, account plan and trial expiry, service limits, and available E4 capacity. Do not assert PAYG guarantees capacity.
- [ ] Explain current checkout estimate. Reference estimate: about USD 9/month for 22 ten-hour weekdays, versus about USD 25/month continuously, for 1 OCPU / 4 GB and 50 GB balanced disk before taxes/extras/allowances. Refresh rates in the tenancy, account for boot/drain buffers, and record actual approved settings.
- [ ] Create compartment `trading-automation` and a monthly budget equivalent to USD 30 with 50/80/100 percent email alerts. Explain that a budget is a notification, not a hard spending cap.
- [ ] Enable account MFA, protect recovery access, and use least-privilege access for operational automation. Do not export account credentials to the app.
- [ ] Create VCN `trading-vcn`, a public subnet, Internet Gateway and default IPv4 route through it. One VM does not need a NAT Gateway, load balancer, Kubernetes or API Gateway.
- [ ] Use an NSG for the VM: TCP 22 from the user's approved public IPv4 /32; TCP 443 for webhook access; TCP 80 only if required for certificate validation/redirect. Leave app and DB ports closed publicly. Configure the guest OS firewall consistently.

**Acceptance:** Networking and costs are reviewed; the final VM configuration is explicit. Do not use broad all-port ingress rules.

### Task 2: VM, reserved IP, SSH and baseline recovery

- [ ] Create the approved on-demand E4 VM using a standard Ubuntu LTS image, 50 GB boot disk, and SSH public-key authentication. Download any OCI-generated private key directly to a secure local location.
- [ ] Allocate `trading-public-ip` as a reserved public IPv4 and assign it to the VM's primary private IP. Replace/reserve the initial ephemeral IP using the actual current console workflow. Record the final public IP without recording private keys.
- [ ] Connect from PowerShell with `ssh -i "C:\path\to\private-key" ubuntu@PUBLIC_IP`; validate the host fingerprint using OCI console evidence. Check `uname -m`, `free -h`, `df -h /`, and `timedatectl`.
- [ ] Update OS packages, verify time synchronization, create non-root app user `dhanwebhook`, and install Python venv tooling, PostgreSQL and Caddy. Keep SSH password authentication disabled; verify a second key session before changing SSH settings.
- [ ] Verify internet egress using a public IP check and Dhan's IP diagnostic. Register only the final verified source address with Dhan when authorized. Do not confuse TradingView sender addresses with broker egress.
- [ ] Point the approved subdomain at the reserved IP and verify DNS from outside OCI. Obtain TLS only after public deployment authorization.
- [ ] Prepare encrypted database/boot recovery backups and retention. Store backup access outside the VM; test restoration to a separate database before live release.

**Acceptance:** SSH and external HTTPS reach the intended VM; the final egress IPv4 matches the Dhan setting. Database ports are not internet-accessible. No orders are placed.

## 5. Proposed file map and contracts

Create only during implementation:

```text
services/dhan_webhook/
  pyproject.toml                  # isolated package, runtime/test dependencies
  .env.example                    # variable names, safe dummy values, dry run
  README.md                       # service operation and SEBI disclaimer
  config/profiles.example.json    # example profiles with live disabled
  src/dhan_webhook/
    config.py                     # settings, redaction, live prerequisites
    models.py                     # strict versioned alert/profile types
    store.py                      # transactions, ownership, audit, recovery
    schema.sql                    # version-1 DB schema
    api.py                        # webhook, liveness/readiness, private UI
    policy.py                     # session, sizing, product and exit checks
    instruments.py                # verified symbol -> broker security mapping
    broker.py                     # narrow Dhan REST adapter and response mapping
    worker.py                     # single executor, reconciliation, lifecycle
    auth.py                       # token provider and expiry checks
    cli.py                        # migrate, serve, work, status, pause, drain
    disclaimer.py                 # standalone copy of repository disclaimer text
  templates/admin.html            # authenticated minimal operations screen
  deploy/
    Caddyfile
    dhan-webhook-api.service
    dhan-webhook-worker.service
    dhan-webhook-backup.service
    dhan-webhook-backup.timer
    OPERATIONS.md                 # setup, restore, scheduler and incident runbook
  tests/
    test_ingress.py
    test_store.py
    test_policy.py
    test_broker.py
    test_recovery.py
    test_admin.py
    test_lifecycle.py
```

Avoid a separate frontend build, microservices or speculative multi-broker abstraction. Use two systemd processes from the same package, one for ingress and one for execution. PostgreSQL is local-only and persists on disk across stop/start.

### External API

- `POST /webhooks/tradingview/{route_key}` accepts only the version-1 JSON below. `route_key` is a random revocable, strategy-scoped capability, not a Dhan credential. Store its hash, redact the URL in app/proxy access logs, and rotate it if exposed. Reject invalid keys and restrict each route to approved profiles.
- Strictly validate JSON types and reject unknown fields. Maximum request body 16 KiB. Compare route credentials safely and apply request-rate limits. Optional sender-IP checks supplement authentication; they do not replace it.
- Persist a valid new signal in one transaction, then return HTTP 202 with its event ID. Return HTTP 200 for an identical already-recorded event; HTTP 409 for reuse of the same ID with a different payload. Return 4xx for invalid payloads. Return 503 when durability is unavailable; do not acknowledge an in-memory-only enqueue.
- Target durable acknowledgment under one second under normal conditions, always within TradingView's three-second request limit. Broker calls never occur in the HTTP request handler.
- `GET /health/live` confirms the HTTP process is up. `GET /health/ready` returns an aggregate, non-sensitive readiness status and 503 when critical prerequisites fail. Detailed health and account information require private admin authentication.
- `/admin` provides authenticated views and POST actions with CSRF protection: mode, profile settings, allowlist, risk caps, received/expired/rejected alerts, order/fill status, token expiry, worker heartbeat, pause and drain. Basic auth alone is not sufficient CSRF protection for browser POST actions. No public credential viewer.

### Alert payload (illustrative test fixture, not a ready-to-trade instruction)

```json
{
  "version": 1,
  "event_id": "breakout-v1:RELIANCE:15:20261218T094500Z:ENTER_LONG:1",
  "profile": "mtf_breakout",
  "symbol": "NSE:RELIANCE",
  "action": "ENTER_LONG",
  "quantity": 1,
  "order_type": "LIMIT",
  "limit_price": "100.00",
  "signal_time": "2026-12-18T09:45:00Z"
}
```

- `limit_price` is a positive decimal string, not binary floating-point money. This sample price is deliberately synthetic.
- `signal_time` is an aware ISO-8601 timestamp. Store UTC; display IST. Reconcile timestamp generation with the actual TradingView mechanism. Do not use bar-open time as signal creation time by accident.
- `action` is `ENTER_LONG` or `EXIT_LONG`; quantity is a strict positive integer. MTF/CNC is selected by the named approved profile. To choose a different product, create/use a distinct profile; do not let an arbitrary alert override product policy.
- `event_id` identifies a logical signal across retries. For Pine intrabar repeated signals, include a persistent sequence or order identity; symbol + bar time alone is insufficient. Confirm strategy-fill versus indicator-alert semantics and avoid sending both for one intended action.
- Route keys and broker credentials must never appear in audit payloads or repository fixtures. TradingView needs only its dedicated scoped webhook capability.

### Profile and risk contract

- A profile defines name, product (`CNC` or `MTF`), allowed symbols, configured share quantity, maximum order gross value, maximum aggregate exposure, daily submission cap, decimal price-deviation tolerance, per-action expiry, pending-order policy and mode.
- Enforce payload quantity equals the configured fixed share quantity in v1. Per-profile and account-level caps both apply. Reserve buying power/exposure for pending and uncertain orders; release it only after a definitive outcome. Include manual/external positions in account-level exposure checks.
- Default live mode is off and allowlist empty. No live fallback values. Any missing required risk field prevents arming.
- No automatic CNC fallback when MTF is ineligible or underfunded. Check actual booked product after execution; alert and block further conflicting orders on a mismatch.
- `EXIT_LONG` may sell only tracked strategy-owned, broker-confirmed available quantity in the same product, less other pending exits. Do not sell unrelated holdings or assume position history is complete. Seed/adopt existing holdings only through explicit audited user action.
- A daily submission cap is not a daily-loss stop. Daily loss liquidation and margin-call automation are outside v1 and must not be implied by the UI.

### Internal contracts

```python
# These interfaces define the implementation boundaries; they are not created yet.
class Broker:
    def readiness(self) -> "BrokerReadiness": ...
    def snapshot(self) -> "AccountSnapshot": ...
    def estimate_margin(self, intent: "OrderIntent") -> "MarginEstimate": ...
    def submit(self, intent: "OrderIntent") -> "SubmitResult": ...
    def reconcile(self, attempt: "OrderAttempt") -> "ReconcileResult": ...

# Define these typed records in models.py, with Decimal monetary fields:
# BrokerReadiness: auth validity, account/segment access, egress-IP status.
# AccountSnapshot: timestamp, holdings by security/product, positions, open orders,
#                 fills, available funds; reject stale/partial snapshots.
# OrderIntent: event/profile/security/exchange/product/side/quantity/type/price,
#              risk reservation and stable correlation ID.
# MarginEstimate: required/available/shortfall and eligibility evidence.
# SubmitResult: accepted+broker ID, definitively rejected+reason, or unknown.
# OrderAttempt: persisted intent/correlation ID, submission time, possible broker ID.
# ReconcileResult: known broker status, filled/pending quantity and product,
#                  or unresolved; no zero-match assumption of non-submission.
```

`store.py` exposes transactional `record_signal`, `claim_signal`, `persist_intent`, `mark_submitting`, `record_submit_result`, `record_reconciliation`, and `set_pause` operations. Define concrete signatures against the records above in Task 3 before callers are written. `policy.py` produces either a validated `OrderIntent` or a structured rejection; it never sends orders.

## 6. Durable execution and recovery design

- Schema tables: `schema_version`, `profiles` (versioned), `routes` (key hashes), `signals`, `order_attempts`, `fills`, `risk_reservations`, `audit_events`, `account_control`. Add unique constraints for `(account_id, event_id)`, correlation ID, and broker trade IDs. Hash canonical validated payloads for conflict detection.
- Signal lifecycle: `RECEIVED -> VALIDATED -> SUBMITTING -> ACCEPTED -> PARTIAL/FILLED/CANCELLED/REJECTED`; side paths `DRY_RUN`, `EXPIRED`, `POLICY_REJECTED`, and `UNKNOWN`. Persist the exact profile version and intent used.
- `SUBMITTING` and its risk reservation must commit before any broker send. Crash after this commit is treated as a possible submission, even if the broker call might never have happened.
- Use one PostgreSQL session-level advisory lock per account for the entire executor lifecycle. A second worker may observe but must never send orders. On loss of DB ownership/connectivity, stop sending; do not auto-reclaim in-flight intents through a generic lease expiry.
- If ownership changes while an old worker may have an HTTP call in flight, the new worker waits and reconciles. The database lock is not broker-side fencing; do not claim it proves exactly-once execution.
- On timeout, disconnect, ambiguous HTTP/server response or crash at the send boundary, mark/retain `UNKNOWN`. Do not automatically retry order POST. Correlation ID is a lookup tool, not a documented broker idempotency guarantee.
- Reconcile unknown attempts against broker order lookup, order book and actual trades. No match can mean propagation delay, not proof the broker rejected. Keep unresolved orders blocked for operator review.
- Track partial fills, cancellations and actual product/quantity separately. Acceptance is not a fill. Persist fill identities uniquely so repeated/out-of-order broker updates cannot double-count.
- Startup sequence: establish ownership -> load unresolved attempts -> validate token/IP -> broker snapshot -> reconcile orders/fills/holdings -> recompute reservations -> mark ready. Trading remains blocked until reconciliation succeeds.
- Check freshness on receipt, claim, and immediately before sending. Reject excessive future clock skew (dry-run baseline 5 seconds), stale signals, invalid ticks, invalid security mapping, unknown market sessions, and failed required data checks.
- Retries for safe read requests are bounded with backoff. Treat API throttling according to the current endpoint rules; respect per-account limits across all processes. If live quote/margin data requires a paid entitlement, verify it; do not replace it with stale scanner prices.
- A persisted pause stops new submissions, not broker-held orders or fills. Drain stops claims, completes/persists reconciliation work, and releases ownership without liquidation. Disable queued intents when switching from dry run to live; never replay historical dry-run signals as live orders.

## 7. Implementation tasks and acceptance tests

### Task 3: Package, strict models and durable ingress

**Files:** `pyproject.toml`, `.env.example`, `config.py`, `models.py`, `schema.sql`, `store.py`, `api.py`, `tests/test_ingress.py`, `tests/test_store.py`.

- [ ] Specify concrete typed records and transaction method signatures before writing callers. Configuration must default to dry run and omit live trade defaults.
- [ ] Write failing tests for identical and conflicting duplicates, strict quantity types (reject bool/fraction/string), invalid action/product/profile/price, stale/future timestamps, oversized requests, invalid keys and DB failure before acknowledgment.
- [ ] Implement the smallest durable ingress and schema migration runner satisfying those cases. Database constraints, not only Python checks, must arbitrate concurrent duplicates.
- [ ] Test simultaneous duplicate requests against real PostgreSQL in an isolated test DB. Mock-only DB tests do not validate uniqueness and transactions.
- [ ] Measure normal and DB-slow acknowledgment behavior; verify a recorded event can be recovered after API process termination.

**Run from service directory:** `python -m pytest tests/test_ingress.py tests/test_store.py -v`.
**Expected:** All specified cases pass; no Broker.submit invocation exists in the HTTP request path.

### Task 4: Policy and instrument/product validation

**Files:** `policy.py`, `instruments.py`, `models.py`, `config/profiles.example.json`, `tests/test_policy.py`.

- [ ] Write failing cases for unknown exchange/series, symbol collision, stale master, quantity/cap breaches, duplicated entry, overlapping exits, incorrect product, unverified MTF eligibility, inadequate margin, account-level external exposure and holiday/out-of-session submission.
- [ ] Implement exact NSE equity security-ID mapping using the current Dhan master, including series, tick size and active status. Keep verified caches local and refresh atomically; ambiguous mapping fails closed.
- [ ] Implement profile-versioned policy, Decimal arithmetic and actual broker-backed eligibility/margin checks. Never assume all MTF stocks receive a fixed leverage.
- [ ] Establish how market/session, quote entitlement and MTF eligibility evidence are obtained from current official sources. If no reliable automated check is available, document an explicit operator-maintained verified snapshot and freshness policy for review before live arming; do not invent an endpoint.

**Run:** `python -m pytest tests/test_policy.py -v`.
**Expected:** Every rejection case produces a specific audit reason and zero submissions; valid fixtures produce an exact immutable OrderIntent.

### Task 5: Fake broker, executor ownership and crash recovery

**Files:** `worker.py`, `store.py`, `broker.py`, `tests/test_recovery.py`, `tests/test_lifecycle.py`.

- [ ] Build a deterministic fake broker recording all sends, independently of the worker database. It must simulate acceptance followed by timeout, delayed visibility, rejection, partial fills and product mismatch.
- [ ] Test interruption before intent commit, after commit/before send, after broker acceptance/before local acknowledgment, and after a partial fill.
- [ ] Test two workers, advisory-lock loss, database loss during broker call, second-worker startup and operator pause/drain.
- [ ] Implement the durable state machine and startup reconciliation. Unknown outcomes must never trigger a second send automatically.
- [ ] Prove dry-run processing records intended orders with zero outbound mutation calls.

**Run:** `python -m pytest tests/test_recovery.py tests/test_lifecycle.py -v`.
**Expected:** Send counts and final exposure remain correct across every boundary; unresolved outcomes block rather than duplicate.

### Task 6: Dhan adapter and authentication

**Files:** `broker.py`, `auth.py`, `config.py`, `tests/test_broker.py`, `README.md`.

- [ ] Refresh official REST schemas and supported enum values, rate limits, auth expiry rules, correlation limits, funds/margin responses, MTF availability and selling/EDIS/DDPI requirements. Use sanitized fixtures; do not log complete account objects.
- [ ] Write HTTP transport tests for exact CNC and MTF request fields, limit prices, rejection mapping, malformed success bodies, timeout and throttling. Disable automatic transport retries for order mutations.
- [ ] Implement the Broker interface with explicit per-request timeouts and redacted logging. A missing order ID in an apparent success is an unknown outcome until reconciled.
- [ ] Initially accept a user-supplied valid token via server-side secret configuration and display expiry status. Require a pre-market readiness check; do not promise indefinite refresh.
- [ ] If daily auth is to be automated, validate the currently supported Dhan login/TOTP/consent flow, obtain user approval to store the additional secrets, and test token rotation/recovery without exposing PIN/TOTP/token values. Manual daily token replacement remains the initial supported path.
- [ ] Perform read-only checks against the live account only when authorized; sandbox contract tests do not prove live MTF eligibility, IP mapping or holdings sale authorization.

**Run:** `python -m pytest tests/test_broker.py -v`.
**Expected:** Exact protocol mapping and failure classification pass; no live order is needed for this task.

### Task 7: Private operations screen and control CLI

**Files:** `api.py`, `cli.py`, `templates/admin.html`, `disclaimer.py`, `tests/test_admin.py`.

- [ ] Implement authenticated read views and CSRF-protected POST operations. Profile changes are versioned and audited; secrets are write-only and never echoed.
- [ ] Implement commands `migrate`, `serve`, `work`, `status`, `pause`, `drain` and an explicit `arm` workflow that checks all live prerequisites. Read-only pages must not mutate state.
- [ ] Test authorization, CSRF, redaction, empty live allowlist, pending unknown intents, dry-run to live transitions and disclaimer presence. Changing product must not reinterpret existing orders or holdings.
- [ ] Keep the UI operational: product, quantity, caps, mode, health and outcomes. Explain that pause is not liquidation, and that app downtime prevents alert-based exits.

**Run:** `python -m pytest tests/test_admin.py -v`.
**Expected:** Unauthenticated users cannot see account details or change settings; users cannot arm incomplete profiles.

### Task 8: Deployment, backups and process supervision

**Files:** `deploy/Caddyfile`, four systemd unit/timer files, `deploy/OPERATIONS.md`, `README.md`.

- [ ] Install the reviewed service under `/opt/dhan-webhook`, venv under `/opt/dhan-webhook/.venv`, config under `/etc/dhan-webhook`, and state outside the release directory. Keep scanner code off the VM.
- [ ] Store app secrets in a root-controlled service configuration with narrowly scoped access; API and worker receive only the credentials each needs. Keep DB bound to loopback/local socket. Do not expose ports 8000 or 5432.
- [ ] Configure Caddy on 443 -> `127.0.0.1:8000`, TLS renewal, scoped body limits and redacted/no webhook-path access logs. Disable credentials in error traces and shell history.
- [ ] Configure systemd API and worker units with dedicated user, safe restart behavior and ordered database startup. Restart must run reconciliation, not bypass it. Avoid reload/restart during live processing except through a drain procedure.
- [ ] Configure daily consistent PostgreSQL backups, encrypted off-VM storage, retention and restricted access. Test restoration and compare event/order/fill counts. Snapshots alone are not the recovery test.
- [ ] Verify from outside OCI: valid TLS, valid alert, bad key, duplicate alert, process restart, DB outage and readiness failure. Keep live mode disabled.
- [ ] Run the full service suite and static checks. Confirm `git diff --check` and that only task-owned files changed.

**Commands after package creation, from service root:**

```text
python -m pip install -e ".[test]"
python -m pytest tests -v
python -m dhan_webhook.cli migrate
python -m dhan_webhook.cli status
```

The implementer must provide these CLI entry points. Tests must use isolated PostgreSQL credentials and must never default to the production DB.

**Acceptance:** One synthetic alert appears in the private audit UI as DRY_RUN, survives process restart and backup restoration, and produces no broker mutation.

### Task 9: TradingView integration and full-session shadow run

**Files:** actual user's Pine/alert source only if named and supplied; integration instructions in `README.md`; transport/recovery fixtures in tests.

- [ ] Inspect the existing alert source and choose one signal mechanism. Do not silently modify a scanner Pine script or add a second alert path.
- [ ] Generate a route credential on the server, map it to the allowed profile, configure the actual TradingView webhook URL and final JSON, and enable TradingView 2FA as required.
- [ ] Ensure stable unique event IDs, correct creation timestamps, explicit limit price, correct exchange prefix, and bar-close/intrabar semantics matching the user's strategy. Strategy backtest fills are not broker fills.
- [ ] Recreate TradingView alerts after changing Pine inputs/source when required; existing alerts may retain an old snapshot.
- [ ] Trigger a test alert, verify receipt/latency and DRY_RUN outcome, then run a complete market session in shadow mode using real account snapshots but no submissions.
- [ ] Record alert counts, unique events, duplicates, stale events, rejected policies, token readiness and worker restarts. Account positions/orderbook must show zero app-created live orders.

**Acceptance:** User-visible TradingView messages and server records match. Missed deliveries are visible through TradingView logs and monitoring; do not claim guaranteed delivery.

### Task 10: Weekday schedule and graceful shutdown

**Files:** `deploy/OPERATIONS.md`, `worker.py`, `tests/test_lifecycle.py`.

- [ ] Use OCI Resource Scheduler outside the VM; a cron job on a stopped VM cannot wake it. Use least-privilege IAM permission only for the tagged instance and required action.
- [ ] Start Monday-Friday at 07:55 IST: OCI UTC cron `55 2 * * 1-5`. App ready target 08:00 IST. If the current console expects a different cron syntax, map the same dates/times and preview upcoming executions before saving.
- [ ] Trading gate follows the verified exchange calendar; weekday boot also happens on weekday holidays but does not authorize trading. Special weekend sessions remain disabled unless separately authorized.
- [ ] At 17:55 IST, local drain task stops claims and checkpoints work. OCI stop action at 18:00 IST: UTC cron `30 12 * * 1-5`. Preserve broker-held orders/holdings. Startup must reconcile even if prior shutdown was abrupt.
- [ ] Validate next five scheduled actions and timezone. Configure an independent missing-heartbeat/failed-start alert for expected uptime and an alert if drain finds unresolved attempts. Do not rely only on monitoring running on the stopped VM.
- [ ] Perform a scheduled stop/start with no live orders and verify reserved IP, TLS, DB persistence, token handling, pause/mode state, ownership and reconciliation.
- [ ] Verify the instance is actually STOPPED in OCI after the stop action and that stopped compute billing behaves as expected. Retained disk/backups remain chargeable.

**Acceptance:** Ready by 08:00, shuts down at 18:00 Monday-Friday, no surprise weekend activity, no IP changes or order replay. Outside uptime the webhook is unreachable; there is no promised overnight inbox. If continuous receipt is needed, design a separately available durable receiver before enabling it.

### Task 11: Live readiness and explicitly authorized canaries

- [ ] Confirm actual risk settings, account authorization, exact symbol, quantity, product, limit price, order validity and current session. Confirm whether the user authorizes automatic execution within these bounds or per-order approval.
- [ ] Verify Dhan source IP, token expiry, account segment access, MTF consent/eligibility/margin, and required delivery-sale authorization. Record evidence without secrets.
- [ ] Resolve overnight protection and manual intervention arrangements. Alert-triggered protection is unavailable when this VM or TradingView delivery fails. Do not sell unrelated positions to test exits.
- [ ] Review all unknown attempts, pending dry-run events, risk reservations, backup/restore evidence, monitoring and scheduled startup tests. Begin with live paused and no backlog eligible for live replay.
- [ ] Obtain explicit authorization for one narrowly specified CNC canary. Verify actual broker order ID, product, fills and resulting position. Any cancellation/exit also needs the applicable authorization.
- [ ] Obtain separate explicit authorization for an MTF canary with exact terms. Validate both actual booked product and the supported exit path before enabling general MTF automation.
- [ ] Only after successful canaries and explicit live activation, arm the approved profiles. Monitor the first full session and compare every signal/intent/order/fill.

**Release gate:** A broker-accepted request followed by worker failure must recover without duplicate submission. No open high-severity security, recovery, product or sizing issue; unresolved outcomes remain blocked and visible.

## 8. Operations and incident response

| Condition | Required behavior |
|---|---|
| Token expired or broker data unavailable | Fail readiness; block sends; request credential restoration |
| Broker send timed out | UNKNOWN, retain reservation, reconcile; never blind resend |
| Worker/VM restarted | Reconcile before ready; expire old queued alerts |
| MTF rejected or booked as CNC | No app fallback; record actual state and block conflicting activity |
| Duplicate event | Return prior receipt; no additional submission |
| New event tries to exit already-pending quantity | Reject against reservations and broker state |
| Database disconnected | Stop sends; no in-memory-only order execution |
| User presses pause | Persist pause; do not imply liquidation/cancellation |
| Deployment rollback | Restore prior compatible code; preserve DB and audit; never replay orders |
| VM fails to start | Notify user externally; manual broker intervention may be needed |
| Signal arrives after shutdown | No receiver; inspect TradingView delivery status; never assume replay |

Pre-market: verify readiness, auth expiry, instruments/session, reservations, mode and limits. After close: reconcile fills/product/positions, check unknowns, create backup, inspect drain. Weekly: inspect costs, security updates and restore evidence. Updates should occur outside live execution with a drain and rollback path.

## 9. Multi-agent execution boundaries

User requested multi-agent work. Delegate only after contracts are fixed, with file ownership to avoid shared edits:

1. Main agent owns contracts, `models.py`, config, integration and deployment decisions.
2. Receiver agent owns API/store and ingress tests after models/schema contracts are agreed.
3. Broker/worker agent owns policy, instruments, broker/auth and execution tests after store contracts are agreed.
4. Independent reviewer inspects failure recovery, secrets, admin controls and release evidence. Review does not place orders or authorize release.

Do not delegate competing changes to shared models/schema. Integrate and run the complete service suite before deployment; use separate fake transport test fixtures rather than live-account tests in parallel.

## 10. Current evidence and references

Research date: 2026-12-18. Refresh drift-prone API, pricing and console details during execution.

- [Dhan team: ngrok unsupported in Cloud; custom webhook app on own infrastructure](https://madefortrade.in/t/ngrok-in-dhan-cloud/93919/2)
- [Dhan source-IP verification](https://blog.dhan.co/support/platforms/dhanhq-api/i-have-added-my-static-ip-s-on-dhan-web-but-my-orders-are-getting-rejected-stating-dh-905-invalid-ip-while-placing-them-through-the-api-what-should-i-do/)
- [Dhan API token validity](https://dhan.co/support/platforms/dhanhq-api/what-is-the-maximum-validity-of-an-api-access-token-in-dhan-apis/)
- [Dhan MTF eligibility/product guidance](https://dhan.co/margin-trading-facility/)
- [Dhan official order reference](https://github.com/dhan-oss/dhanhq-skills/blob/main/skills/dhanhq/references/orders.md)
- [TradingView webhook constraints](https://www.tradingview.com/support/solutions/43000529348-how-to-configure-webhook-alerts/)
- [TradingView webhook resubmission](https://www.tradingview.com/support/solutions/43000735201-webhook-resubmission/)
- [OCI instance creation](https://docs.oracle.com/en-us/iaas/Content/Compute/Tasks/launchinginstance.htm)
- [OCI reserved public IPs](https://docs.oracle.com/en-us/iaas/Content/Network/Tasks/managingpublicIPs.htm)
- [OCI Internet Gateway and HTTPS](https://docs.oracle.com/en-us/iaas/Content/Network/Tasks/managingIGs.htm)
- [OCI scheduler](https://docs.oracle.com/en-us/iaas/Content/Compute/Tasks/howto-start-stop-instance.htm)
- [OCI scheduler UTC settings](https://docs.oracle.com/en-us/iaas/Content/resource-scheduler/tasks/create-manage.htm)
- [OCI stopped compute billing](https://docs.oracle.com/en-us/iaas/Content/Compute/Tasks/resource-billing-stopped-instances.htm)
- [OCI budgets are soft limits](https://docs.oracle.com/en-us/iaas/Content/Billing/Concepts/budgetsoverview.htm)
- [OCI trial/account guidance](https://www.oracle.com/cloud/free/faq/)
- [Oracle current price list](https://www.oracle.com/cloud/price-list/)

## 11. Next Codex session prompt

```text
Read AGENTS.md, HANDOFF.md, CLAUDE.md and
docs/superpowers/plans/2026-12-18-oci-dhan-webhook-implementation.md.

Use this plan to build the OCI-hosted TradingView-to-Dhan application.
Use multi-agent implementation with agreed contracts and file ownership.
Preserve unrelated scanner work. Begin with repository inspection and a dry-run
local implementation. Gather missing OCI/domain/TradingView and risk settings
while continuing independent local work. Keep credentials out of chat and Git.
Do not provision paid resources, deploy publicly, push changes or place live
orders until I explicitly authorize the relevant action. Verify recovery from
ambiguous broker outcomes before any live release. Update the plan checkboxes
and HANDOFF.md with fresh evidence and remaining work.
```

---

*⚠️ Disclaimer: I am not a SEBI registered investment advisor. All content is for educational and informational purposes only and does not constitute investment advice. Please consult a SEBI registered investment advisor before making any investment decisions. Investments in securities market are subject to market risks, read all related documents carefully before investing.*
