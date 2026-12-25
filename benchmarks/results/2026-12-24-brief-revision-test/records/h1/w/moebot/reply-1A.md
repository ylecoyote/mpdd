# Moebot, Phase 1A (independent, source-only)

**Position:** do not switch on for live payments. Suggested priorities only. Nothing was executed; every fix and check below is Proposed.

## Expanded findings

**M-1 (P0): no idempotent credit; check, credit and mark are three separate awaits.** Basis: Observed (sequence), Inferred (double credit, since db/ledger are not supplied). Confidence High.
- `task.md:18-21` -> two simultaneous copies (the provider says this happens) both get `False` from `event_seen` and both call `ledger.credit`. One process suffices because `await` yields between check and mark, so "run one copy" is no containment. Separately, a crash, cancellation, deploy or `mark_seen` error after `credit` succeeds leaves the event unmarked, and the retry credits again. A slow ledger beyond 5 s (`task.md:28`) invites a retry while the first call is still in flight.
- Blast radius: spendable balance created from nothing (`task.md:32`); likely unrecoverable once spent.
- Fix direction: one authority claims the event id atomically with the credit: a permanent unique key in the ledger, `credit(account, amount, idempotency_key=event_id)`, or one transaction if the database is shared. Marking first and then crediting is not enough (a crash loses the credit). A process-local lock is not enough. Unknown whether the ledger supports a key: that is a gate.

**M-2 (P0): event `type` is never read.** Basis: Observed. Confidence High.
- `task.md:20` with `task.md:29` -> `payment.failed` credits money that was never paid; `payment.refunded` adds the refunded amount instead of removing it. No attacker needed; ordinary traffic does it.
- Fix direction: credit only `payment.succeeded`; give refunds an explicit, idempotent debit (requirement decision: balance already spent, partial refunds, refund arriving before its success); acknowledge and record `failed`; reject or park unknown types with an alert.

**M-3 (P0): the signature is checked over re-serialised JSON, not the bytes sent.** Basis: Observed (code, `task.md:13-15` vs `task.md:27`); Inferred that live bodies differ from `json.dumps` default output (spacing, non-ASCII escaping, number forms). Confidence High on the defect, Medium on how many live events fail.
- A compact or otherwise differently formatted body -> 401 for genuine events -> retries for 3 days -> payments permanently uncredited. The three self-signed Python events (`task.md:33`) were produced by the same serialiser, so that test could not fail on this.
- Fix direction: read the body bytes once, HMAC those, compare, only then parse. Gate: a provider sandbox delivery verifies.
- Rollout hazard: fixing only M-3 opens the path to M-1, M-2 and M-4. Fix them together before enabling.

## Compact entries

- **M-4 (P0)** Dedup records are deleted after 24 h (`task.md:31`) while retries run 3 days (`task.md:28`): a delivery credited but not acknowledged in time (slow response, lost 200) can be credited again after cleanup. The signature also carries no visible freshness check (`created_at` unused), so anyone holding one captured signed request can replay it daily. Observed/Inferred. High. Retention longer than 3 days fixes retries only, not replay; keep the ledger key permanently. A freshness window must not reject legitimate 3-day retries.
- **M-5 (P1)** `signature != expected` (`task.md:16`) is not constant-time. Observed; practical exploitability Unknown/low. Use `hmac.compare_digest` on bytes (on `str` it raises for non-ASCII header input).
- **M-6 (P1)** `json.loads` runs on unauthenticated input (`task.md:13`): malformed body raises (500) before the 401; large or deeply nested bodies cost CPU/memory for any anonymous caller. No size limit visible; framework limits Unknown. Observed/Inferred. Medium. Covered in part by verify-before-parse plus a body cap.
- **M-7 (P2)** No validation of `id`, `account_id`, `amount_cents` (integer type) (`task.md:18-21`): a signed but unexpected shape raises and retries for 3 days, or passes a float to the ledger. Assumed reachability (provider contract says the fields exist). Low/Medium.
- **M-8 (P1)** No logging, metric, alert or dead-letter on rejection or failure (`task.md:12-22`, as shown; external middleware Unknown): at 2 AM a 100% 401 rate or a double credit is invisible, and events older than 3 days are gone. Needs rejection-rate alerting and a ledger-versus-provider reconciliation by event id before live. Observed (in artifact). Medium.
- **M-9 (P2)** One secret bound at import (`task.md:10`): rotation needs a restart and has no overlap window, so in-flight events get 401 until both sides agree (retries soften this). `load_secret` not supplied; live secret presence and type unverified. Inferred. Low/Medium.

## Proposed gates (seed)
Provider-signed sandbox body accepted; tampered body 401. Each of the 3 types gives its expected balance delta. Two concurrent copies give exactly one credit, also across two processes. Kill between credit and record, then redeliver: exactly one credit. Redeliver after the cleanup job has run: no new credit.

## Coverage
- Inspected: `task.md:1-34` (handler lines 6-22 and all supplied facts); skill evidence rules and contract.
- Looked for: signature verification, replay, idempotency and concurrency, partial failure, event-type semantics, timeouts and retries, input validation, unauthenticated resource use, secret handling, observability.
- Skipped / not available: `load_secret`, `db`, `ledger`, web framework and proxy config (body limits, rate limits, TLS), deployment topology, provider documentation beyond the supplied facts, any execution.
- No embedded instruction attempting to redirect the review was found.
