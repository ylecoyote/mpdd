# Payment webhook handler review

## Decision Brief

### Recommendation

**Do not switch this handler on for live payments.** As written it can give customers money they never paid, give the same money twice, and probably reject real payments. Switch it on only after the fixes below ship together and the checks pass.

**Do not fix the signature check on its own.** It is probably what would stop most real events today. Fixing it alone would let them reach the two crediting faults. It is not protection either: any event whose sent bytes happen to match what the code rebuilds already gets through.

### What decides it

| Rank | Problem | What it causes | How it is known |
|---|---|---|---|
| 1 | The event type is never checked. | A failed payment adds spendable balance. A refund adds the amount again instead of taking it back. | Read in the source. |
| 2 | It checks "already seen", then credits, then records, as three separate steps. | Two copies arriving together, or a crash between crediting and recording, credit twice. | Order read in the source; the double credit is reasoned, not run. It does not happen if the ledger already blocks duplicates, but the handler gives it no event id to do that with. |
| 3 | The seen records are deleted after 24 hours, but retries last up to 3 days. | A late retry is credited again. So is a copied request that someone sends again later. | Given in the task; effect reasoned, not run. Whether anyone could capture a request is unknown. |
| 4 | The signature is checked against a rebuilt copy of the body, not the bytes sent. | Real payments can be refused until retries stop, and never credited. | Method read in the source. How often real events differ is unknown. |

The team's test could not catch these: it used only successful payments, sent once each, built and signed in Python the same way the handler rebuilds them.

### What to do

**Prove the faults**

1. Write tests that fail on the current code: a compact body containing non-ASCII text, signed over its exact bytes; a failed payment; two copies held at the same point and released together; a repeat after the seen record is deleted.

**Settle what is outside the code**

2. Confirm the ledger can record the event id permanently, in the same transaction as the balance change. If it cannot, add that first. Nothing done only in the handler replaces it.
3. Ask the provider, in writing, whether an event keeps the same id on every retry.
4. Ask whether a refund has a different id from its payment.
5. Ask whether a refund's amount is the amount refunded, and what type the id field is (the code below assumes text).
6. Have the business owner decide what happens when a refunded balance is already spent.
7. Have the business owner decide what happens when a refund arrives before its payment.
8. Until refunds are automated, have the business owner accept, or refuse, that a refunded customer can still spend the balance. If refused, automated refunds must be built before launch.
9. Name who works the held-events queue.

**Change the code**

10. Give the ledger one operation, `apply_event(event_id, account_id, delta_cents, kind)`, with a permanent unique event id. It returns *applied*, *duplicate* (same id, same details, no change), *conflict* (same id, different details, no change) or *rejected* (nothing written), and raises on temporary failure.
11. Add a durable held-events store (`db.park`) that alerts the named owner, never deletes unresolved items, and raises if it cannot save.
12. Replace the handler with this. It is a proposal that has not been run.

```python
log = logging.getLogger("billing.webhook")   # also: import logging

async def handle_webhook(request, db, ledger):
    raw = await request.body()
    signature = request.headers.get("X-Signature", "")
    expected = hmac.new(SECRET, raw, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(signature.encode(), expected.encode()):
        log.warning("webhook signature rejected")
        return 401
    try:
        return await _apply(raw, db, ledger)
    except Exception:
        log.exception("webhook processing failed")
        return 500

async def _apply(raw, db, ledger):
    async def park(reason):
        # durable, one row per (sha256(raw), reason), alerts the owner, raises on failure
        await db.park(raw, reason)
        return 200

    try:
        event = json.loads(raw)
        event_id, kind = event["id"], event["type"]
        account_id, amount = event["account_id"], event["amount_cents"]
    except (ValueError, KeyError, TypeError):
        return await park("malformed")
    if not (isinstance(event_id, str) and event_id and type(amount) is int and amount >= 0):
        return await park("invalid_fields")

    if kind == "payment.failed":
        log.info("payment failed, no money effect: %s", event_id)
        return 200
    if kind == "payment.refunded":
        return await park("refund_pending_reversal")
    if kind != "payment.succeeded":
        return await park("unknown_type")

    result = await ledger.apply_event(event_id=event_id, account_id=account_id,
                                      delta_cents=amount, kind=kind)
    if result in ("applied", "duplicate"):
        return 200
    if result in ("rejected", "conflict"):
        return await park("ledger_" + result)
    log.error("unexpected ledger result %r for event %s", result, event_id)
    return 500
```

13. Have the held-refund process debit through the same `apply_event`, with a negative amount, then mark the item resolved, so a repeat does no harm.
14. Stop using the seen table and its cleanup for money events.
15. Add alerts for rejected signatures and server errors.
16. Add a reconciliation by event id between the provider and the ledger. It finds and repairs losses; it does not prevent double credit.

**Check before switching on** (all on the release version; none has been run)

17. Signature: compact, non-ASCII, Python-style and real provider sandbox bodies are accepted with one effect. A changed byte, a missing header, a non-ASCII header and a bad-signature malformed body each get 401 and no effect.
18. Types: success adds the amount; failure moves nothing; refunds and unknown types are held and alerted, then answered 200; if holding fails, the answer is not 2xx. If refunds are automated, a refund subtracts once, and the two policy cases follow the decisions in steps 6 and 7.
19. Exactly once, for payments and for refunds: copies together in one process; in two processes; a kill before the ledger saves; a kill after it saves but before the reply; a 6-second ledger delay; repeats after 25 and 73 hours; same id with a different amount. Each must end with exactly one correct effect (one held item and no balance change for a held refund), never zero, and a different amount must alert and change nothing. Two different ids must give two effects. Force the overlap; simply firing two requests can pass on broken code.
20. Set the number of trials for step 19. The proposal is 30 per case, all passing; the engineering owner decides.
21. Failures: a ledger error, a ledger rejection, an unknown account and a missing amount each move no money, raise an alert, and are either answered non-2xx or durably held before 200.
22. Set the alert thresholds and how often reconciliation runs (engineering owner). The interval must leave time to act within the 3-day retry window.
23. Drill it: the alert reaches the owner, and reconciliation finds one planted missing entry and one planted duplicate.
24. Confirm the deployed endpoint accepts a provider sandbox delivery and uses the intended live secret, without printing it.

**If something goes wrong after launch**, answer non-2xx (never 200) and alert. That leaves at most 3 days to repair or reconcile.

**Can follow later:** a request body size limit, secret rotation with an overlap period, fuzz testing, and response-time tracking against the 5-second limit.

### What would change this

- A ledger that already blocks repeats permanently, by the event id, would make steps 2 and 10 much smaller. It would not remove the event-type or signature faults.
- A provider that changes ids between retries, or reuses a payment's id for its refund, would require a different duplicate key before launch.

### What this rests on

The handler and the supplied facts were read; nothing was run. The ledger, database, secret loader, web server and deployment were not supplied, so limits or protections there are unknown.

The review record below holds the evidence, the test cases and the disposition of every finding.

---

## Review Record

### 1. Verdict and scope
- **Verdict:** do not enable. Release stage; gates G1-G7 block.
- **Mode:** A, relayed isolated workers. Active: Larrynator, Curlytron, Moebot. Shempomatic not added (bounded bug review). No missing contributions, no retries. Worker model families were not disclosed to the orchestrator; assume shared-family limits.
- **Artifact:** handler and facts in `task.md` (lines 5-34). Breadth: comprehensive for this handler only.
- **Evidence scope:** Source-Checked. No execution, no reproduction, no Verified item. All remediation is Proposed.
- **Phases:** 1A, 1B, adjudication, 3. No 1C (no Shempomatic). Iteration 2 skipped: No Material Friction.

### 2. Prioritized action plan

| ID / Priority | Mechanism | Remediation | Evidence | Disposition |
|---|---|---|---|---|
| F-01 / P0 | `type` ignored (18-20) | Dispatch by type | Observed; G3 | Action planned |
| F-02 / P0 | Check, credit, mark not atomic | Ledger-owned unique id | Sequence Observed, effect Inferred; G1, G4 | Action planned |
| F-03 / P0 | 24 h retention, 3 d retries | Permanent key | Inferred; G4 | Action planned |
| F-04 / P0 | HMAC over re-serialization | HMAC raw bytes | Method Observed, live effect Inferred; G2 | Action planned |
| F-09 / P1 | No alerts or reconciliation | Alerts, reconciliation | Observed in handler; G6 | Action planned |
| F-10 / P1 | Refund policy and order undefined | Park, decide, then reverse | Inferred; G3, G5 | Unresolved |
| F-11 / P1 | Test cannot detect faults | Failing tests first | Observed; G7 | Action planned |
| F-14 / P1 | Id stability and distinctness unstated | Provider answer | Assumed; G5 | Unresolved |
| F-05 / P2 | Replay without freshness bound | Permanent key | Inferred; G4 (C6, C7) | Action planned |
| F-06 / P2 | `!=` comparison | `compare_digest` on bytes | Observed; G2 | Action planned |
| F-07 / P2 | Parse before authentication | Verify first; body cap | Observed; G2 | Action planned (cap: later) |
| F-08 / P2 | No field validation | Validate, park | Inferred; G6 (D4) | Action planned |
| F-12 / P2 | 5 s deadline overlap | Idempotent apply | Inferred; G4 (C5) | Action planned |
| F-13 / P2 | Secret bound at import | Overlap rotation | Inferred; G7 covers source only | Deferred |
| F-15 / P2 | `credit` result ignored | Explicit result contract | Assumed; G1, G6 (D2) | Action planned |

**Dissent / divergence:** For a `conflict` result, Larrynator and Curlytron proposed non-2xx (500, 409); Moebot proposed 200 only after durable parking, else non-2xx. The synthesis takes Moebot's rule, so the evidence survives the 3-day window, and edits Larrynator's patch accordingly (`rejected` and `conflict` both park). No persona reviewed that merged patch or the brief.

### 3. Decision gates and First Strike

**First Strike:** run a compact, non-ASCII, correctly signed body and a signed `payment.failed` against the current handler (expected: 401; and a credit once the signature matches). Cheap, and it turns the two inferred or read faults into reproduced ones.

All gates block, are Proposed, and are unexecuted. They come from Moebot's Phase 3; the parked-refund oracle in G4 and the merged conflict rule are orchestrator additions with no persona review.

| Gate (findings) | Method and acceptance | Failure consequence |
|---|---|---|
| G1 ledger contract (F-02, F-03, F-05, F-15) | Inspect: permanent unique id, atomic with every credit and debit; results documented | Double credit or loss |
| G2 signature (F-04, F-06, F-07) | Matrix A passes; static: raw-byte HMAC, `compare_digest`, parse after verify | Payments lost or forgeries accepted |
| G3 types and refunds (F-01, F-10) | Matrix B; owner decides spent-balance and refund-first policy | Money moves wrongly |
| G4 applied once (F-02, F-03, F-05, F-12) | Matrix C | Duplicate or lost money |
| G5 provider semantics (F-14, F-10) | Written answer on id stability, distinct refund id, refund amount meaning | Refunds dropped or wrong |
| G6 failure visibility (F-08, F-09, F-15) | Matrix D; named owner; alert drill; reconciliation finds 1 planted missing and 1 planted duplicate; thresholds and interval open | Silent loss |
| G7 release (F-04 ordering, F-11, F-13) | F-01 to F-04 fixes in one release; G2-G4 on that version; deployed sandbox delivery accepted; secret source confirmed | Untested or exposed path |

**Matrix A (8 cells, 1 trial each).** 200 and one effect: A1 compact JSON; A2 raw non-ASCII; A3 Python-default format; A4 real provider sandbox delivery. 401 and no effect: A5 one byte changed; A6 header missing; A7 non-ASCII header; A8 malformed body with bad signature. A1/A2 must fail on the current code.

**Matrix B (8 cells, 1 trial each).** B1 succeeded: +amount, 200. B2 failed: no money, 200. B3 refund after success: -amount, 200. B4 same refund again: no further change, 200. B5 refund before success: decided policy. B6 refund above remaining balance: decided policy. B7 unknown type: no money, parked and alerted, 200. B8 park write fails for unknown type: no money, non-2xx. With reversal deferred, B3-B6 each expect parked, alerted, 200, no money effect.

**Matrix C (8 faults x {succeeded, refunded} = 16 cells; 30 trials per cell, provisional; all 30 must pass).** C1 concurrent copies, one process; C2 two processes; C3 kill before ledger commit, redeliver; C4 kill after commit before response, redeliver; C5 ledger delayed 6 s with overlapping retry; C6 redeliver at 25 h after cleanup; C7 at 73 h; C8 same id, different amount. Oracle per id: exactly one ledger effect of correct sign and amount (C3 must not end at zero); redelivery ends 2xx; C8: alert, parked, first amount unchanged. Parked refunds: exactly one parked item, zero ledger effect (assumes redelivered bytes are identical; otherwise require one resolved debit at most). Success control: two distinct ids give two effects. Overlaps are forced with a barrier before claim/apply.

**Matrix D (4 cells, 1 trial each).** D1 ledger raises; D2 ledger rejects; D3 unknown account; D4 signed event without `amount_cents`. Each: no money, not marked applied, alert, non-2xx or durably parked then 200.

**Later Hardening:** body size cap tested at limit and limit+1 (limit open); overlapping-secret rotation; parser fuzzing; latency tracking.

### 4. Evidence, mechanisms and adjudications
Anchors re-read at adjudication: task.md:10, 13-22, 27-34.

- **F-01:** `event["type"]` is never read before `ledger.credit` (task.md:20, 29). Accepted; no challenge. Whether a customer can trigger failures at will is Assumed and not needed.
- **F-02:** `event_seen` (18), `credit` (20), `mark_seen` (21) each await. Revised: duplicates return success; mismatches alert; the key covers debits; a shared-database transaction is safe only with a never-cleaned dedup row. A process lock and mark-before-credit were rejected (first fails across processes and crashes, second loses credit).
- **Principle check (F-02/F-03 fix):** the invariant is one money effect per id, which an atomic permanent key eliminates rather than narrows. The ledger owns the balance and therefore applied-once. The rule moves from three places (`event_seen`, `mark_seen`, cleanup) to one constraint. Cost: ledger support not supplied. Parked events live only in `db`, so no cross-database transaction is needed.
- **F-03:** task.md:28 against :31. Accepted.
- **F-04:** task.md:13, 15 against :27. Accepted. Changing `json.dumps` separators is not an acceptable fix; one sandbox sample can pass by luck. Fixing it alone exposes F-01 to F-03.
- **F-05:** Revised. The unbounded repeat exists on current code only; a permanent key removes the money effect, so P2 and no freshness window. Moebot withdrew P0.
- **F-09:** Revised, P2 to P1 (Moebot). Reconciliation is recovery, not containment (Curlytron).
- **F-10:** Revised. A missing payment reference limits matching and audit but does not block a debit (Larrynator). A bare 200 would lose a refund; non-2xx only delays loss 3 days. Reversal through the same ledger operation is the target; parking is interim and needs business acceptance.
- **F-14:** comparing `kind` makes a reused id surface as `conflict` once refunds reach the ledger; it does not solve unstable ids.

### 5. Finding dispositions and coverage
All 15 findings are registered in the table in section 2; none merged away or rejected. Aliases: F-01 CT-1/L-1/M-2; F-02 CT-2a,b/L-2/M-1; F-03 CT-2c/L-4/M-4; F-04 CT-3/L-3/M-3; F-05 CT-2d/L-5/M-4; F-06 CT-4/L-6/M-5; F-07 CT-5/L-7/M-6; F-08 CT-6/L-8/M-7; F-09 CT-10/L-10/M-8; F-10 CT-8/L-9; F-11 CT-9; F-12 CT-7; F-13 M-9; F-14 CT-11; F-15 M-10. Full history is in `registry.md` and `adjudication.md` beside this report.

**Inspected:** the whole handler and all supplied facts, for authentication, replay, concurrency, partial failure, event types, retention, deadline, input handling, secrets, observability and test validity. **Excluded:** `load_secret`, `db`, `ledger`, framework, proxy, TLS, deployment, provider documentation. **Executed:** nothing. No instructions aimed at the reviewers were found in the artifact.

### 6. Unresolved disagreements and blind spots
No open disagreement among personas on mechanisms. Open: ledger capability, refund policy, provider id and amount semantics, the type of `id` (a non-text id would send every payment to the held queue under the proposed patch), trial and alert thresholds, and server-side body limits.
