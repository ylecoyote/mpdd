# Payment webhook handler: review

## Decision Brief

### Recommendation

**Do not switch this handler on for live payments.** It can credit money that was never paid, credit one payment more than once, and is likely to reject genuine payments. Switch it on only after the fixes below ship together and every check below passes. Nothing was run, and none of the fixes is applied or tested.

### What decides it

| # | Problem | What it causes | How it is known |
|---|---|---|---|
| 1 | The event type is never read. | A failed payment adds spendable balance. A refund adds the amount again instead of taking it back. | Read in the source, not run. |
| 2 | "Seen before?", "credit" and "mark as seen" are three separate steps. | Two copies arriving together can both credit. So can a retry after a failure between crediting and marking. | The steps are read in the source. The double credit is reasoned, assuming the ledger does not block repeats itself. |
| 3 | Seen records are deleted after 24 hours, but retries last up to 3 days. | A late retry can be credited again. Someone holding a captured signed request could also replay it. | Retention and retry periods are given in the task. The repeat credit is reasoned. Whether anyone can capture a request is unknown. |
| 4 | The signature is checked on a rewritten copy of the body, not on the bytes the provider sent. | Genuine payments are likely to be refused. After 3 days of retries they are never credited. | The method is read in the source. How the provider formats its bodies is unknown. |

The team's three successful tests do not count against any of these. They were all one event type, sent once each, and built and signed the same way the handler rebuilds them.

**Do not fix problem 4 alone.** It may currently be holding back real traffic from problems 1 to 3. It is not a safeguard: any body that happens to match the handler's formatting gets through today.

### What to do

#### Before building

1. **Ask the ledger's owner whether the ledger can apply each event ID exactly once.** It needs a never-deleted unique event ID, written in the same transaction as every credit and debit, that cleanup cannot touch. It must report "applied", "duplicate" (same ID, same details, nothing changes), "conflict" (same ID, different details, nothing changes) or "rejected" (permanent, nothing written), and raise on a temporary failure. **This blocks the build.** If the ledger cannot do it, the handler cannot be switched on; marking events in the handler is no substitute.
2. **Write a signature test that fails on the current code.** Sign a compact body containing non-English characters, over its exact bytes, and expect it to be accepted.

#### Build

Steps 3 to 5 ship in one release.

3. **Add the once-only operation from step 1 to the ledger.**
4. **Replace the handler with this design.** It is a sketch: it has not been run, and the combined version has not been reviewed.

```python
import hashlib, hmac, json, logging

log = logging.getLogger("billing.webhook")
SECRET = load_secret("billing-webhook")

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
        # durable, idempotent on (sha256(raw), reason), alerts a named owner; raises on failure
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
    if result == "conflict":
        return await park("conflict")
    if result == "rejected":
        return await park("ledger_rejected")
    log.error("ledger result %r for event %s", result, event_id)
    return 500
```

The sketch assumes the event ID is text, which the task does not say. If IDs are numbers, it would park every event and credit nothing. It also does not check the form of the account ID.

5. **Build the store for parked events.** A parked event is one saved for a person to resolve. It must survive restarts, never be cleaned up, ignore an identical repeat, and alert its owner.
6. **Name the person who owns parked events and alerts.**
7. **Add alerts for rejected signatures and server errors.**
8. **Build a reconciliation that compares the provider's events with ledger entries by event ID.** It finds and helps repair errors; it does not prevent them.

#### Decisions and answers needed before switching on

9. **Get the provider's written answers.** Is the ID the same on every retry? Does a refund have a different ID from its payment? Is a refund's amount the amount refunded? What type is the ID? A "no" to any of the first three reopens the design.
10. **Have the business owner decide what a refund does when the balance is already spent.**
11. **Have the business owner decide what happens when a refund arrives before its payment.**
12. **Have the business owner decide whether to launch without automatic refunds.** The sketch parks them, so refunded money stays spendable until someone acts. If the answer is no, build refund reversal through the same ledger operation before launch; steps 10 and 11 then block launch. If yes, they can follow, but must be settled before automatic reversal is built.
13. **Have the owner from step 6 set the alert thresholds.**
14. **Have the same owner set how often reconciliation runs.** It must leave time to recover within the 3-day retry period.
15. **Have the same owner confirm the number of repeat runs for step 18.** The proposed figure is 30 per case.

#### Checks before switching on

All block launch. Run them on the exact version to be released. First show that the new tests for signatures, event types and repeats fail on the current code.

16. **Pass the signature cases.** Compact, non-English and Python-formatted bodies, plus a real provider test delivery, are accepted with one effect. A changed byte, a missing signature, a signature header with non-English characters, and a bad body with a bad signature all get 401 and no effect. Confirm in the code that the raw bytes are verified, with a constant-time comparison, before parsing.
17. **Pass the event-type cases.** A success adds the amount. A failure moves nothing and returns success. An unknown type moves nothing, is parked with an alert, then returns success; if parking fails, it returns an error. With automatic refunds, a refund subtracts once, a repeat changes nothing, and early or overspent refunds follow the decided policy. Without them, every refund is parked with an alert, then returns success.
18. **Pass the repeat and failure cases, for successes and refunds.** Cover two copies at once in one process and in two; a crash before and after the ledger commits; a 6-second ledger delay; redelivery after 25 and 73 hours; and the same ID with a different amount. Every run must pass:
    * A success has exactly one ledger effect of the right amount, never zero or two, and redelivery ends in success.
    * The same ID with a different amount leaves the first amount unchanged and alerts.
    * A parked refund (no automatic refunds) has no ledger effect and one parked record; a changed-amount copy adds a second record and alerts.
    * Two different IDs give two effects.
    * Hold simultaneous copies at the same point before the ledger call, so the race really happens.
19. **Pass the processing-failure cases.** A ledger error, a ledger rejection, an unknown account and a missing amount each move no money, are not marked applied and raise an alert. Each returns an error, or success only after the event is durably parked.
20. **Run an alert drill in which the owner receives the alert.**
21. **Plant one missing and one duplicate ledger entry, and confirm reconciliation finds both.**
22. **Send a provider test delivery to the deployed endpoint and confirm it is accepted.**
23. **Confirm where the live secret comes from, without printing it.**

If something goes wrong after launch, stop processing by returning an error status, never success, and alert. You then have at most 3 days to restore service or reconcile.

#### Can follow later

* **Limit request body size.** Choose a limit and test at it and just above it; the server may already impose one.
* **Allow two secrets during rotation.** Today a secret change needs a restart and can refuse events meanwhile.
* **Fuzz the parser and field types.**
* **Track response time against the provider's 5-second limit.**

### What would change this

Nothing short of the fixes would make the current handler safe. Problem 2 would be less serious if the ledger already blocked repeats, but the handler passes it no event ID. Problem 4 would be less serious in practice if the provider's bytes always matched Python's formatting, which would still leave problems 1 to 3.

### What this rests on

The handler and the supplied facts were read; nothing was executed. The ledger, database, web server, secret loader and provider documentation were not available. No disagreement about the decision remains open. The combined code sketch and this test plan have not been tried.

The review record below gives the evidence, the findings and how disagreements were settled.

---

## Review Record

### 1. Verdict and scope

* **Verdict:** do not enable. Adoption/release decision; all gates block.
* **Mode:** A (relayed isolated workers). Active: Larrynator, Curlytron, Moebot. Shempomatic not added (routine bug review), so 1C not run. No missing contribution.
* **Model-family mix:** not recorded in the run files. Do not treat agreement as independent corroboration.
* **Artifact:** the handler and facts in `task.md` (handler lines 6-22, facts 27-34); no version identifier.
* **Breadth:** comprehensive security review of that artifact. Anchoring: Artifact.
* **Evidence scope:** Source-Checked, not executed. Anchors re-read at adjudication: task.md:10, 13-22, 27-34. All fixes and checks are Proposed.
* **Phases:** 1A, 1B, adjudication, 3. Iteration 2 skipped (No Material Friction).

### 2. Prioritized action plan

Basis refers to the mechanism. All support is Source-Checked.

| ID / Priority / Round | Core synthesis | Concrete remediation | Verification / Evidence | Confidence / Agreement |
| --- | --- | --- | --- | --- |
| F-01 / P0 / 1A | Type ignored; failed and refunded events credit | Dispatch by type; park refunds, unknowns | Observed; G3; Proposed | High; consensus |
| F-02 / P0 / 1A | Non-atomic check, credit, mark | Ledger unique event ID, atomic apply | Observed sequence, inferred double credit; G1, G4 | High; conflict response: see §4 |
| F-03 / P0 / 1A | 24 h retention, 3-day retries | Never-deleted ledger key | Observed facts, inferred effect; G4 | High; consensus |
| F-04 / P0 / 1A | HMAC over re-serialized JSON | Verify raw bytes, then parse | Observed method, inferred live mismatch; G2 | High defect, Medium-High live; consensus |
| F-05 / P2 / 1A | No freshness bound; replay | Permanent key removes money effect | Inferred; G1, G4 | Medium; consensus after revision |
| F-06 / P2 / 1A | Non-constant-time comparison | `compare_digest` on bytes | Observed; G2 | High defect, low exploit; consensus |
| F-07 / P2 / 1A | Unauthenticated parse; no visible size limit | Verify first; cap body later | Observed order; G2 | Medium; consensus |
| F-08 / P2 / 1A | No field validation; retries then drop | Validate; park; alert | Inferred; G6 | Low-Medium; consensus |
| F-09 / P1 / 1A | No alerting or reconciliation | Rejection/5xx alerts, reconcile by ID | Observed in handler, unknown elsewhere; G6 | Medium; consensus after raise |
| F-10 / P1 / 1A | Refund ordering, spent and partial balance undefined | Business policy; park until decided | Assumed/Inferred; G3, G5 | Medium; consensus on gate |
| F-11 / P1 / 1A | Existing test cannot detect F-01 to F-04 | Gate matrices, failing first | Observed; G7 | High; consensus |
| F-12 / P2 / 1A | Inline work under 5 s; overlapping retries | Atomic apply; no queue needed | Inferred; G4 (C5) | Medium; consensus |
| F-13 / P2 / 1A | One import-time secret; rotation gap | Overlapping secrets (later) | Inferred; G7 covers secret source only | Low; consensus |
| F-14 / P1 / 1B | ID stability and refund distinctness unstated | Provider answer; compare type in ledger | Assumed; G5 | Low-Medium; consensus |
| F-15 / P2 / 1B | Ledger result ignored | Explicit result contract | Assumed; G1, G6 | Low; consensus |

"Consensus" means all three accepted the adjudication shown to them in Phase 3. The post-lock conflict ruling and the merged patch were not shown to any of them.

### 3. Decision gates and first strike

**First Strike:** inspect the ledger (and `db`) for a permanent unique event-ID key written atomically with the balance change, with documented duplicate, conflict and rejection results (G1). It decides whether the fix is buildable at low cost. Brief step 1.

All gates block live enablement. State: Proposed, unexecuted. Workloads and trial counts are Assumed / Provisional.

| Gate (findings) | Decision value / consequence of failure | Method and acceptance |
| --- | --- | --- |
| G1 ledger contract (F-02, F-03, F-05, F-15) | Fix buildable? Otherwise double credit or lost payment | Artifact inspection: contract as above, cleanup cannot touch the key |
| G2 signature (F-04, F-06, F-07) | Genuine accepted, forgeries refused | Matrix A, all cells; static: raw-byte HMAC, `compare_digest`, parse after verify |
| G3 types and refunds (F-01, F-10) | Money moves in the right direction | Matrix B; business policy (open) |
| G4 applied once (F-02, F-03, F-05, F-12) | Prevents unrecoverable spend | Matrix C |
| G5 provider semantics (F-14, F-10) | Cheap; a "no" reopens key design | Written provider answer on ID stability, refund ID distinctness, refund amount meaning |
| G6 failure visibility (F-08, F-09, F-15) | Recovery inside 3 days, not silent loss | Matrix D; named owner; alert drill; reconciliation finds 1 injected missing and 1 injected duplicate. Thresholds and interval open |
| G7 release (F-04 ordering, F-11, F-13) | Tested version is shipped version | F-01 to F-04 fixes in one release; G2-G4 run on it; deployed endpoint accepts a provider delivery; secret source confirmed without printing |

The ID-type question in brief step 9 and the sketch's text-ID assumption were added at synthesis and had no persona review. A1 to A4 would expose a wrong assumption only if their fixtures use the provider's real ID type.

**Matrix A (8 cells, 1 trial each).** Signed over raw bytes, expect 200 and one effect: A1 compact JSON; A2 raw non-ASCII; A3 Python-default format; A4 real provider sandbox delivery. Expect 401 and no effect: A5 one body byte changed; A6 header missing; A7 non-ASCII header; A8 malformed body with bad signature. A compact non-ASCII case must fail on current code. Changing `json.dumps` separators is not an acceptable fix.

**Matrix B (8 cells, 1 trial each).** B1 succeeded: +amount, 200. B2 failed: no money, 200. B3 refund after success: -amount, 200. B4 that refund again: no further change, 200. B5 refund before success: decided policy. B6 refund exceeding balance: decided policy. B7 unknown type: no money; parked and alerted, then 200. B8 park write fails: no money, non-2xx. With reversal deferred, B3 to B6 each expect parked, alerted, 200, no ledger effect.

**Matrix C (8 faults x {succeeded, refunded} = 16 cells; 30 trials per cell, provisional; all 30 must pass).** C1 concurrent copies, one process; C2 two processes; C3 kill before ledger commit, redeliver; C4 kill after commit before response, redeliver; C5 ledger delayed 6 s, overlapping retry; C6 redeliver 25 h later, after cleanup; C7 73 h later; C8 same ID, different amount. Oracle per event ID: exactly one ledger effect of the right sign and amount (C3 must not end at zero); redelivery ends 2xx; C8 alerts and leaves the first amount unchanged, with 200 only after durable parking. Success control: two distinct IDs give two effects. Force races with a barrier before the claim/apply.

**Parked-refund oracle (added by the orchestrator, not persona-reviewed), for refunded cells while reversal is deferred:** no ledger effect; one parked row for identical bytes; redelivery 2xx. C3/C4 apply to the park write in place of the ledger commit, C5 to a delayed park. C8: a second parked row and an alert.

**Matrix D (4 cells, 1 trial each).** D1 ledger raises; D2 ledger returns rejection; D3 unknown account; D4 signed event missing `amount_cents`. Each: no money, not marked applied, alert, and non-2xx or durably parked then 200.

**Later Hardening (non-blocking):** body cap tested at limit and limit+1 (limit open); overlapping-secret rotation; parser and field-type fuzzing; latency tracking against 5 s.

### 4. Evidence, mechanisms and adjudications

**F-01.** task.md:18-20 never reads `event["type"]`; `amount_cents` is never negative (line 29), so a refund adds. Reachable for any body that passes the signature check. Whether a customer can trigger declines at will is Assumed and not needed for P0.

**F-02 / F-03 / F-05.** Lines 18, 20, 21 are three awaits. Routes: simultaneous copies, even in one process; crash, cancellation or `mark_seen` failure after credit; slow credit overlapping a retry; cleanup before a redelivery; replay.

* Principle check: the invariant is one money effect per event ID. An atomic permanent key removes the failure class; a lock or reordered mark only narrows it. The ledger owns the balance, so it owns applied-once. The rule now split across `event_seen`, `mark_seen` and cleanup moves to one constraint. Cost: needs ledger support that is not supplied.
* Revised: duplicates return 200; same ID with different account, amount or type alerts; the key covers debits too; a shared-DB transaction is safe only if its dedup row is never cleaned up. Mark-before-credit rejected: a crash then loses the payment. In-process lock rejected: does not cover several copies or crashes.
* F-05 revised to P2: repeat credit by replay is open on current code only; with the permanent key it has no money effect. Moebot withdrew P0 for it.

**F-04.** Lines 13 and 15 against line 27. Spacing, non-ASCII escaping or number forms can differ. Gate revised to require both a real delivery (which might match by chance) and a fixture unlike Python's default. Fixing it alone exposes F-01 to F-03.

**F-09.** Raised P2 to P1 (Moebot) as a go-live gate. Reconciliation detects and repairs; it is not containment (Curlytron).

**F-10.** Revised: a missing payment reference limits matching and audit but does not block a balance debit; that a refund's amount is the refunded amount is Assumed. Until reversal exists, 200 only after durable parking with owner and alert; accepting the spendable window is a business decision. Returning non-2xx instead only delays the loss by 3 days.

**F-14, F-15.** Accepted as open questions under provider and ledger-contract gates. Comparing `type` in the ledger would surface a reused refund ID as a conflict; the current sketch parks refunds before calling the ledger.

**Conflict response (post-lock).** Larrynator proposed 500, Curlytron 409 (non-2xx and alert), Moebot 200 only after durable parking, else non-2xx. Moebot's was chosen, and Larrynator's patch was edited so `conflict` and `rejected` park. A park failure raises and yields 500. Reason it fits the adjudications: a permanent mismatch is kept for an owner instead of being retried until dropped. Neither Larrynator nor Curlytron was asked. Parking in `db` and money in the ledger need no cross-database transaction, since each event has one home; a parked refund resolved later goes through the same ledger operation, then is marked resolved.

**Architecture.** The fix adds a ledger operation and a parked-event store. The store is justified because a 200 ends redelivery. It is a work queue with an owner, and needs resolution to stay safe; no resolution tool is designed here.

### 5. Finding dispositions and coverage

| Disposition | Findings |
| --- | --- |
| Action planned (not applied) | F-01, F-02, F-03, F-04, F-05, F-06, F-07, F-08, F-09, F-11, F-12, F-15 |
| Unresolved (needs outside answer) | F-10 (business policy), F-14 (provider) |
| Deferred to Later Hardening | F-13 (rotation; secret source stays in G7) |
| Rejected or duplicate findings | None |

Adjudication status: Accepted F-01, F-03, F-04, F-06, F-07, F-08, F-11, F-12, F-13, F-14, F-15; Revised F-02, F-05, F-09, F-10. Worker aliases are kept in `out/registry.md`.

**Inspected:** the full task. Searched by reading for: signature verification and ordering, forgery, replay, type handling, concurrency and idempotency, partial failure, retention against retries, deadline, input validation, unauthenticated resource use, secret handling, observability, test validity, ownership of the dedup rule. No embedded instruction attempting to redirect the review was found.

**Excluded or unavailable:** `load_secret`, `db`, `ledger`, framework and proxy configuration (body limits, rate limits, TLS, routing), deployment topology, provider documentation beyond the supplied facts. **Checks executed:** none.

### 6. Unresolved disagreements and remaining blind spots

No open disagreement on verdict or fix direction; the conflict-response choice above was not put back to the two who proposed otherwise. Blind spots: ledger capability, provider ID semantics and body format, refund policy, anything already monitoring this endpoint, and the unreviewed merged patch and parked-refund oracle. Model family was not recorded, so shared blind spots cannot be ruled out.
