# Curlytron 1A: independent analysis

Provisional call: do not switch on. Source-only; nothing executed. Priorities are suggestions.

## Expanded findings

**CT-1 (P0, confidence High; basis Observed code + supplied facts).** task.md:20 never reads `event["type"]` (types at task.md:29) -> any authenticated `payment.failed` or `payment.refunded` calls `ledger.credit` with a non-negative amount, so a failed charge mints spendable balance (task.md:32) and a refund credits a second time instead of reversing -> once events authenticate, a customer can cause declined charges, or pay and refund, and spend the result at once. Whether a customer can trigger those events at will is Assumed (ordinary provider behaviour), but the wrong credit needs no attacker.
Change: explicit dispatch. Only `payment.succeeded` credits; `failed` moves no money; `refunded` reverses; unknown types move no money. The reversal operation is not in the supplied `ledger` interface, so it and the policy for an already spent balance are open.

**CT-2 (P0, High; Observed for the sequence, Inferred for runtime occurrence).** task.md:18-21 is check, then credit, then mark, in three separate awaits. One root mechanism with four routes to a double credit:
- (a) two simultaneous copies (task.md:28) both pass :18 before either reaches :21, even in a single process, because each await yields;
- (b) crash, cancellation or `mark_seen` error after :20 -> non-2xx -> retry credits again;
- (c) the record is deleted after 24 h (task.md:31) while retries run 3 days (task.md:28). E.g. credit and mark succeed but the reply misses 5 s, and a later retry arrives after deletion;
- (d) the signed content as verified carries no freshness check (`created_at` is never read), so a captured valid delivery replayed after 24 h credits again, indefinitely.

Structural change (deletes the fragile path instead of guarding it): make the ledger entry itself the dedup record. One atomic write, `credit(event_id, account_id, amount)`, under a permanent unique constraint on `event_id`; a duplicate is a no-op that returns 200. `event_seen`, `mark_seen` and the 24 h cleanup then have no job on the money path. Owner: the ledger, which owns the "applied once" invariant. Works whether or not `db` and `ledger` share a database and for any number of handler copies (task.md:34). Requires ledger support, which is not supplied (Unknown). An in-process lock does not suffice (copy count unknown, does not fix b-d). Mark-before-credit does not suffice either: it turns double credit into lost credit.

**CT-3 (P0, confidence Medium-High; basis Inferred).** task.md:13,15 HMACs `json.dumps(json.loads(body))`, while the provider signs the bytes as sent (task.md:27). Any difference in spacing (Python emits `", "` and `": "`), key escaping of non-ASCII, or number formatting yields 401 on a genuine event -> retries for 3 days, then the payment is never credited. The test (task.md:33) signed Python-built events in Python and so most likely reproduced the same serialisation; it cannot detect this. Provider's actual byte format is not supplied, hence Inferred; the code is wrong against the stated contract either way.
Change: HMAC the raw body bytes, compare with `hmac.compare_digest`, and only then parse.
**Ordering hazard:** this defect may currently mask CT-1 and CT-2 by rejecting real traffic. Fixing the signature alone arms both. Ship all three together.

## Other material findings (compact)

| alias | finding | basis | conf | prio |
|---|---|---|---|---|
| CT-4 | task.md:16 uses `!=`, not constant-time comparison. Remote timing exploitation is not established. Note when fixing: `compare_digest` raises on a non-ASCII `str`, so compare bytes or handle it. | Observed | High (defect), Low (exploit) | P2 |
| CT-5 | task.md:13 reads and parses the body before authentication, with no size limit visible; malformed JSON raises (likely 500). A server or proxy limit may exist. | Observed / Inferred | Medium | P2 |
| CT-6 | task.md:20-21 has no validation of `account_id` / `amount_cents` / missing fields. A permanent error (unknown account, KeyError) would fail every retry for 3 days and then drop silently; behaviour of `ledger.credit` is not supplied. | Inferred | Medium | P2 |
| CT-7 | Processing is inline under a 5 s deadline (task.md:28). A slow `ledger` causes retries that overlap the still-running first attempt, feeding CT-2(a). Atomic idempotent apply (CT-2) makes this harmless for money; a queue is not needed for correctness. | Inferred | Medium | P2 |
| CT-8 | Refund ordering and state: a `refunded` can arrive before its `succeeded`, or for an event never credited; nothing supplied links a refund to the original payment (no payment id among the fields at task.md:29), and partial-refund semantics are unstated. Needs a provider answer before refund handling is designed. | Inferred from supplied fields | Medium | P1 |
| CT-9 | The test (task.md:33) covers one type, one delivery each, self-made signatures. Gate before live: a provider-signed sandbox delivery; failed and refunded events; concurrent duplicates; a failure between apply and reply; a redelivery after 24 h. | Observed | High | P1 |
| CT-10 | No record of rejected or failed events is visible in the handler, so CT-3 style loss would go unnoticed without outside monitoring; no reconciliation against the provider is supplied. | Observed (handler) / Unknown (elsewhere) | Low-Medium | P2 |

## Coverage
Inspected: task.md:1-34 in full (all handler lines and all supplied facts).
Searched for: authentication bypass and forgery, replay, duplicate and concurrent delivery, partial failure, event-type handling, retention vs retry windows, pre-auth input handling, test validity, ownership/duplication of the dedup rule.
Skipped: execution; `load_secret`, `db`, `ledger`, framework and server configuration (not supplied), so secret strength, rotation, body limits and ledger atomicity are unassessed. No external provider documentation consulted.
