# Larrynator 1A: independent analysis

**Preliminary verdict: do not switch on for live payments.** This is a source-only review. Nothing was executed or verified. All fixes below are Proposed.

## Expanded findings

### L-1: every non-succeeded event type is credited (suggested P0)
- **Anchor:** task.md:18-20. `event["type"]` is never read.
- **Invariant:** the balance rises only for money actually received.
- **Failure:** a correctly signed `payment.failed` adds spendable money. A `payment.refunded` adds the amount a second time instead of reversing it, because `amount_cents` is never negative (task.md:29).
- **Basis / confidence:** Observed, High. It depends on signature verification passing for that body (see L-3), so today the reach depends on the provider's serialization.
- **Minimum fix:** credit only `payment.succeeded`. `payment.refunded` needs a defined, idempotent reversal in the ledger, including the case where the balance is already spent. Acknowledging a refund with 200 and doing nothing would silently lose it.

### L-2: credit is not exactly-once (suggested P0)
- **Anchor:** task.md:18, 20, 21: check, then act, then record, with `await` points between and no atomic claim.
- **Invariant:** each event id has at most one ledger effect.
- **Failures:**
  - (a) Two simultaneous copies (task.md:28) both see "not seen" and both credit. This can happen even in one asyncio process, so the unknown instance count does not remove it.
  - (b) The process crashes, is cancelled, or `mark_seen` fails after `credit` succeeds. The retry credits again.
  - (c) A `credit` slower than 5 s draws a retry that overlaps the original (task.md:28).
- **Basis / confidence:** the sequence is Observed. The double credit is Inferred, High, unless `ledger.credit` deduplicates internally. It is not supplied and receives no event id, so it cannot key on one.
- **Fix:** the ledger should own the invariant: `credit(..., idempotency_key=event["id"])`, backed by a durable unique constraint in the same transaction as the balance change.
  - A seen-table claim made *before* the credit is not enough on its own. A crash after the claim loses the payment.
  - If `db` and `ledger` share one database, one transaction holding a unique insert and the credit also works. If they do not, the ledger-side key is required.
- **Principles:** First Principles: this removes the double-credit class instead of narrowing the race. SRP: the ledger owns "applied once", and the handler's `event_seen` stops being authoritative. DRY: one dedupe rule replaces the check/mark pair. No in-process lock, because it does not cover several copies or crashes.

### L-3: the signature is checked over a re-serialization, not the sent bytes (suggested P0)
- **Anchor:** task.md:13, 15, against task.md:27.
- **Invariant:** MAC input equals the exact bytes the provider signed.
- **Failure:** `json.dumps(json.loads(body))` uses `", "` and `": "` separators and `\uXXXX` escapes, and can reformat numbers. Any provider body that differs (compact JSON, raw UTF-8, other whitespace) gets 401. The provider retries for 3 days and then, on the supplied facts, stops: customers pay and are never credited.
- **Why the test missed it:** the three events were built and signed by the team in Python (task.md:33). That test very likely reproduces the handler's own serialization, so it cannot tell the two behaviours apart.
- **Basis / confidence:** the mismatch in method is Observed. That real deliveries fail is Inferred, Medium-High, because the provider's exact formatting is not supplied.
- **Fix:** `raw = await request.body()`, compute the HMAC over `raw`, compare, then parse `raw`.
- **Check (unexecuted):** send a provider-generated test delivery, or a compact-JSON fixture with non-ASCII text signed over its raw bytes.

## Compact findings

| Alias | Finding | Basis | Confidence | Priority |
|---|---|---|---|---|
| L-4 | Dedupe records expire after 24 h (task.md:31), but retries last up to 3 days and duplicates are allowed (task.md:28). A redelivery after cleanup credits again. Example: the credit succeeds, responses fail or are slow, and a retry arrives at hour 30. Retention must be permanent for the ledger key, or at least longer than any possible redelivery. Fixing only the race (L-2) leaves this open. | Observed facts, Inferred consequence | High | P0 |
| L-5 | No freshness bound: a captured validly signed request can be replayed after 24 h (task.md:15-21, 31). A durable key (L-2, L-4) closes the money effect. A `created_at` window is optional and must not reject legitimate 3-day retries. | Inferred. Capture feasibility Unknown | Medium | P2 once L-4 is fixed |
| L-6 | `signature != expected` is not constant-time (task.md:16). Use `hmac.compare_digest`, on bytes or with non-ASCII headers handled, because it raises `TypeError` on non-ASCII `str`. | Observed. Remote exploitability Unknown | Medium | P1 |
| L-7 | The body is parsed before authentication (task.md:13). An unauthenticated malformed body raises, presumably giving 500 rather than 401, and unsigned input reaches the parser. Resolved by the L-3 ordering, plus a handled parse error. | Observed order, Inferred status | High / Medium | P2 |
| L-8 | No schema or value checks on `id`, `account_id`, `amount_cents` (integer type) (task.md:18-21). A signed but unexpected shape gives an exception and 3 days of retries, or a wrong value passed to the ledger. | Inferred. Reachability Unknown (provider-signed only) | Low | P2 |
| L-9 | Once `type` is handled, a refund can arrive before its success event (retries reorder deliveries). The supplied event fields include no payment reference that links the two, so the reversal design needs to confirm one exists. | Assumed | Low-Medium | P1, gate on the refund design |
| L-10 | No logging or alert for rejected or failed events, and no reconciliation against the provider (task.md:12-22). Losses such as L-3 would be silent from this handler. Surrounding infrastructure is unknown. | Observed absence in handler | Medium | P2 |

## Coverage
- **Inspected:** task.md in full (handler task.md:6-22 and facts task.md:27-34), my specification, the SKILL.md contract section, references/evidence.md.
- **Searched for, by reading:** signature verification and ordering, type handling, idempotency under concurrency, crash and retention, status codes against retry behaviour, input validation, timing safety, replay, deadline.
- **Not treated as defects:** returning a bare integer (task.md:30 says it is sent as the status). `SECRET` type and encoding: the accepted tests imply `hmac.new` takes it. Import-time loading means rotation needs a restart, which I note only as a residual.
- **Skipped or unknown:** `load_secret`, `db` and `ledger` implementations, framework body limits, TLS and routing, deployment topology. No code executed.
- **No injection attempt** found in the artifact.
