# Payment webhook handler: review

# Part 1: Decision brief

## Recommendation

**Do not switch this handler on for live payments.** It can give customers money they never paid, credit one payment twice, and fail to credit real payments. Switch it on only after the four faults below are fixed together and the checks in step 6 pass.

## Why

1. **It never looks at the event type.** Every accepted event is credited. A failed payment adds money, and a refund adds the amount again instead of taking it back. No attacker is needed, and the customer can spend the balance at once.

2. **It can credit the same payment twice.** It checks whether it has seen the event, then credits, then records it, as three separate steps. Two copies arriving together can both pass the check. A crash or error after the credit but before the record means the retry credits again. This rests on the assumption that the ledger (whose code was not supplied) does not block duplicates itself; it is given no event id to do so with.

3. **The duplicate records are deleted too soon.** They last 24 hours, but the provider retries for up to 3 days. A retry that arrives after deletion is credited again. Someone who captured a signed delivery could also resend it after 24 hours; whether anyone could capture one is unknown.

4. **It checks the signature against the wrong bytes.** The provider signs the body as sent. The handler parses it, writes it out again in Python's format, and checks that. If the provider formats JSON differently in any way, real payments are rejected, and after 3 days of retries they are never credited. We do not know the provider's format, so whether this happens in practice is inferred.

The team's test could not catch any of these. It signed three successful events built in Python and sent each once.

**Do not fix the signature check on its own.** It may currently be rejecting much of the real traffic that would trigger faults 1 to 3. Any body that happens to match Python's format reaches them already.

## What to do

Steps 1 to 6 all block go-live.

1. **Do this first: find out whether the ledger can apply an event exactly once.** It needs to store the event id under a permanent unique key, in the same transaction as the balance change, for both credits and debits. If it cannot, that has to be built. Also find out how it reports a rejected credit, because the handler currently ignores the result.

2. **Ask the provider, in writing:** does an event keep the same id across retries? Does a refund get a different id from its payment? Is a refund's amount the amount refunded?

3. **Decide the refund policy** (a business decision): what happens when the money is already spent, or a refund arrives before its payment. If automatic reversal is not ready at launch, save each refund durably with a named owner and an alert *before* answering 200. The customer can keep spending that money until someone acts, and someone with authority must accept that.

4. **Fix the handler in one release.**
   - Check the signature over the raw bytes with a constant-time comparison, and parse only afterwards.
   - Credit only successful payments. Record failed ones without moving money.
   - Replace the seen-check, record and 24-hour cleanup on the money path with the ledger's permanent key. A true duplicate gets 200.
   - For an unknown type, a refund awaiting policy, invalid data, a ledger rejection, or a repeated id with different contents: save it durably and alert, then answer 200. If saving fails, answer with an error so the provider retries.

   A proposed patch is in the record. It has not been run, and the merged version was not re-reviewed.

5. **Make failures visible.** Alert on rejected signatures and server errors, name an owner for saved events, and reconcile the ledger against the provider by event id. Reconciliation finds and repairs losses; it does not prevent double credits and is no reason to launch early.

6. **Test before enabling.** At minimum:
   - a real delivery from the provider's test environment;
   - a compact, non-English-text body that fails on today's code;
   - failed and refunded events;
   - two copies at once, in one process and across two;
   - a crash just after the credit;
   - redelivery after 25 and 73 hours.

   Force the two copies to collide; simply sending two requests can pass on the broken code. The full list is in the record.

If something goes wrong after launch, answer with an error rather than 200 and alert. That leaves at most 3 days to repair or reconcile before the provider gives up.

Lower-priority items (request size limit, secret rotation, fuzz testing, response-time tracking) can wait and are listed in the record.

## What would change this

- **The ledger already refuses duplicates** on some stable key: the double-credit risk would be smaller than stated. The handler passes it no event id today, so this seems unlikely. The event-type and signature faults would still block.
- **The provider's bytes always match Python's format:** real payments would not be rejected now, but faults 1 to 3 would then be fully exposed.
- **The provider reuses the payment's id for its refund, or changes ids between retries:** the proposed duplicate protection would need a different key.
- **The ledger cannot write the id and balance together:** go-live waits until it can.

## How far to trust it

The handler and the supplied facts were read; nothing was run. The ledger, database, secret loader, web server settings and number of running copies were not available. Three reviewers working separately each found the four main faults. Their models may share blind spots, so that agreement is not proof. No disagreement about the recommendation remains. The fixes and tests are proposals.

*The supporting record follows.*

---

# Part 2: Review record

## 1. Verdict and scope

**Verdict:** do not enable. P0: F-01 to F-04.

- **Mode:** A (relayed isolated workers). Phases run: 1A, 1B, adjudication and lock, 3, synthesis. Lock result: No Material Friction, so 2 was skipped.
- **Personas:** Larrynator, Curlytron, Moebot. All contributions received. Shempomatic not used (routine bug review of a small handler), so 1C did not run.
- **Model-family mix:** not recorded; treat shared-family limitations as possible.
- **Artifact:** the handler and facts in `task.md` (no commit or version identifier). Line numbers below refer to `task.md`.
- **Breadth:** comprehensive security and correctness review of the supplied handler only.
- **Evidence:** Source-Checked. Anchors `task.md:10, 13-22, 27-34` were re-read at adjudication. Nothing was executed, reproduced or verified. All remediations and checks are Proposed.

## 2. Prioritized action plan

All findings are Source-Checked. "Basis" describes the original claim.

| ID / Priority / Round | Core synthesis | Concrete remediation | Basis / Gate | Confidence / Position |
| --- | --- | --- | --- | --- |
| F-01 / P0 / 1A | `type` ignored; all events credit | Explicit dispatch by type | Observed / G3 | High; unchallenged |
| F-02 / P0 / 1A | Non-atomic check, credit, mark | Ledger-owned permanent event key | Observed sequence, inferred effect / G1, G4 | High; fix revised |
| F-03 / P0 / 1A | 24 h dedup, 3-day retries | Same permanent key | Observed facts, inferred effect / G4 | High |
| F-04 / P0 / 1A | HMAC over re-serialized JSON | HMAC raw bytes, then parse | Observed method, inferred live mismatch / G2 | High defect; Medium-High live |
| F-05 / P2 / 1A | No freshness bound; replay | Closed for money by F-02 key | Inferred / G4 (C7) | Medium; revised |
| F-06 / P2 / 1A | Non-constant-time `!=` | `compare_digest` on bytes | Observed / G2 | High defect; Low exploit |
| F-07 / P2 / 1A | Unauthenticated parse, no visible limit | Verify first; cap body later | Observed / G2 (parse only) | Medium |
| F-08 / P2 / 1A | No field validation | Validate; park invalid events | Inferred / G6 | Low-Medium |
| F-09 / P1 / 1A | No alerting or reconciliation | Alerts, owner, reconcile by id | Observed in handler / G6 | Medium; raised from P2 |
| F-10 / P1 / 1A | Refund order, spent balance undefined | Policy; park until decided | Assumed, inferred / G3, G5 | Medium; revised |
| F-11 / P1 / 1A | Test cannot detect F-01 to F-04 | New test matrices | Observed / G7 | High |
| F-12 / P2 / 1A | Slow processing overlaps retries | Idempotent apply; track latency | Inferred / G4 (C5) | Medium |
| F-13 / P2 / 1A | One secret, loaded at import | Confirm live source; rotation later | Inferred / G7 | Low |
| F-14 / P1 / 1B | Event id semantics unstated | Provider answer; conflict detection | Assumed / G5, C8 | Low-Medium; open |
| F-15 / P2 / 1B | Ledger result ignored | Define and handle results | Assumed / G1, D2 | Low; open |

### Proposed patch (not applied, not executed)

Larrynator's patch, edited at synthesis so that `conflict` and `rejected` are parked. The merged form was not persona-reviewed. `ledger.apply_event` and `db.park` do not exist in the supplied interfaces.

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
    if result in ("rejected", "conflict"):
        return await park("ledger_" + result)
    log.error("ledger result %r for event %s", result, event_id)
    return 500
```

**Ledger contract:** one transaction writes the balance change and a never-deleted unique `event_id`. `applied`: written. `duplicate`: same id and identical `account_id`, `delta_cents`, `kind`; no change. `conflict`: same id, different fields; no change. `rejected`: permanent refusal; nothing written. Transient failures raise. After a lost commit reply, redelivery returns `duplicate`.

**Limits of the patch:** it does not type-check `account_id` (it relies on the ledger rejecting a bad one) and has no body size cap. Automatic refund reversal is not implemented; when added it must use the same ledger operation and key, and a parked row is marked resolved only after the apply succeeds.

## 3. Decision gates and first strike

Decision: enable live payments. All gates block; none has been executed. G1 to G7 and Matrices A to D come from Moebot's Phase 3; the additions marked "synthesis" had no persona review. Expected value is what the gate settles.

| Gate (findings) | Method and acceptance criterion | Expected value / consequence of failure |
| --- | --- | --- |
| G1 ledger contract (F-02, F-03, F-05, F-15) | Inspect ledger/db: permanent unique event key, atomic with every credit and debit, untouched by cleanup; duplicate, conflict and rejection results documented | Whether the fix is buildable / double credit or lost payment |
| G2 signature (F-04, F-06, F-07) | Matrix A all cells pass; static check: HMAC over raw bytes, `compare_digest`, parse after verify | Genuine accepted, forgeries refused / lost payments |
| G3 types and refunds (F-01, F-10) | Matrix B; business owner decides spent-balance and refund-first policy (open) | Money moves in the right direction / free balance |
| G4 applied once (F-02, F-03, F-05, F-12) | Matrix C | No observed duplicate or loss / unrecoverable spend |
| G5 provider semantics (F-10, F-14) | Written answer: id stable across retries; refund id differs from payment id; refund `amount_cents` is the refunded amount. Any "no" reopens key design | Cheap, settles key design / dropped or wrong refunds |
| G6 failure visibility (F-08, F-09, F-15) | Matrix D; named owner; alert drill; reconciliation by event id finds 1 injected missing and 1 injected duplicate entry. Alert thresholds and reconciliation interval: open | Recovery inside 3 days / silent loss |
| G7 release (F-04, F-11, F-13) | F-01 to F-04 fixes in one release; G2 to G4 run on that version; provider sandbox delivery accepted by the deployed endpoint; live secret source confirmed without printing it | Tested version is shipped version / exposed money path |

**Matrix A (8 cells, 1 trial each).** Correctly signed over raw bytes, expect 200 and one effect: A1 compact JSON; A2 raw non-ASCII; A3 Python default format; A4 real provider sandbox delivery. Expect 401 and no effect: A5 one body byte changed; A6 header missing; A7 non-ASCII header; A8 malformed body with bad signature. A compact non-ASCII fixture must also be shown to fail on the current code. Changing `json.dumps` separators is not an acceptable fix.

**Matrix B (8 cells, 1 trial each).** B1 succeeded: +amount, 200. B2 failed: no money, 200. B3 refund after success: -amount, 200. B4 that refund again: no further change, 200. B5 refund before success: decided policy. B6 refund exceeding remaining balance: decided policy. B7 unknown type: no money, parked and alerted, 200. B8 parking fails for unknown type: no money, non-2xx. B5 and B6 stay blocked until decided. If reversal is deferred, B3 to B6 each expect no ledger debit, one parked record, owner alerted, 200.

**Matrix C (8 faults x {succeeded, refunded} = 16 cells; 30 trials per cell, Assumed / Provisional; all 30 must pass).**

- C1 concurrent copies, one process
- C2 concurrent copies, two processes
- C3 kill before ledger commit, redeliver
- C4 kill after commit, before response, redeliver
- C5 ledger delayed 6 s, overlapping retry
- C6 redeliver 25 h later, after cleanup
- C7 redeliver 73 h later, after cleanup
- C8 same id, different amount

Oracle per event id: exactly one ledger effect of the right sign and amount (C3 must not end at zero); redelivery ends 2xx. C8: first amount unchanged, the second delivery parked and alerted before the 200. While reversal is deferred (synthesis), each refunded cell expects zero ledger effects and one parked record per distinct body (C8 keeps both). Success control: two distinct ids give two effects. Force C1 and C2 with a barrier just before the apply. Show the race, retention and type cases failing on the current code before trusting a pass.

**Matrix D (4 cells from Moebot plus D5 from synthesis, 1 trial each).** D1 ledger raises: non-2xx. D2 ledger returns rejection. D3 unknown account. D4 signed event missing `amount_cents`. D5 non-integer `amount_cents`. Every cell: no money, not marked applied, alert. D2 to D5: durably parked then 200, or non-2xx.

**First strike:** inspect the ledger (or ask its owner) for the G1 contract. It decides whether the main fix is a handler change or also a ledger change.

**Later hardening (non-blocking):** body size cap tested at limit and limit+1 (limit open); overlapping-secret rotation; parser and field fuzzing; response latency against the 5 s deadline.

## 4. Evidence, mechanisms and adjudications

- **F-01** (`task.md:18-20, 29, 32`): `type` is never read before `ledger.credit`. Whether a customer can cause declines at will is Assumed and not needed for P0.
- **F-02** (`task.md:18-21, 28`): separate awaits, no atomic claim. Concurrent copies can race even in one process. Principle check: the invariant is one money effect per event id; a permanent key written with the balance change removes the failure class, while a lock or reordered mark only narrows it. The ledger owns the balance, so it owns applied-once. The rule, now split across `event_seen`, `mark_seen` and the cleanup job, moves to one constraint. Cost: needs ledger support not supplied.
  - **Ruling: Revised.** Upheld challenges: a duplicate returns success; a same-id mismatch alerts; the key covers refund debits; a shared-database transaction is safe only if its dedup row is never cleaned up. Mark-before-credit alone and process-local locks are rejected (lost credit; does not cover crashes or several copies).
- **F-03** (`task.md:28, 31`): **Accepted.** Longer retention would cover retries only; the permanent key covers both.
- **F-04** (`task.md:13-15, 27, 33`): **Accepted**, gate tightened: one provider sample might match Python's format by chance, so a deliberately different fixture is also required. Release constraint: ship with F-01 to F-03.
- **F-05:** **Revised.** Unbounded repeat credit applies to the current code, given a captured delivery. With the permanent key replay has no money effect. No freshness window is required; one must not reject legitimate 3-day retries.
- **F-09:** **Revised**, P2 to P1 with a go-live gate. Reconciliation is detection and repair, not containment.
- **F-10:** **Revised.** A missing payment reference limits matching and audit but does not by itself block a balance debit; this assumes the refund amount is the refunded amount.
- **Parked events:** a non-2xx only delays loss to the end of the 3-day window, and a 200 ends redelivery, so 200 follows only a durable park.
- **Same-id conflict (synthesis ruling):** Larrynator's patch returned 500 and Curlytron's returned 409, with Curlytron's gate expecting non-2xx. **Accepted:** Moebot's refinement, 200 only after durable parking, else non-2xx. Retries cannot resolve a content conflict, and the parked record keeps it for the owner. Larrynator and Curlytron were not asked about this ruling.
- **F-06, F-07, F-08, F-11, F-12, F-13:** **Accepted.** Suggested P1 for F-06 and F-07 was lowered to P2 and accepted by the suggesting personas.
- **F-14, F-15:** **Accepted** as open questions held by gates.

## 5. Finding dispositions and coverage

| ID | Adjudication | Disposition | Aliases |
| --- | --- | --- | --- |
| F-01 | Accepted | Action planned | CT-1, L-1, M-2 |
| F-02 | Revised | Action planned | CT-2a/b, L-2, M-1 |
| F-03 | Accepted | Action planned | CT-2c, L-4, M-4 (retry) |
| F-04 | Accepted | Action planned | CT-3, L-3, M-3 |
| F-05 | Revised | Action planned (via F-02) | CT-2d, L-5, M-4 (replay) |
| F-06 | Accepted | Action planned | CT-4, L-6, M-5 |
| F-07 | Accepted | Action planned; size cap Deferred | CT-5, L-7, M-6 |
| F-08 | Accepted | Action planned | CT-6, L-8, M-7 |
| F-09 | Revised | Action planned | CT-10, L-10, M-8 |
| F-10 | Revised | Unresolved (policy) | CT-8, L-9 |
| F-11 | Accepted | Action planned | CT-9 |
| F-12 | Accepted | Action planned | CT-7 |
| F-13 | Accepted | Deferred (rotation); live secret check in G7 | M-9 |
| F-14 | Accepted | Unresolved (provider) | CT-11 |
| F-15 | Accepted | Unresolved (ledger contract) | M-10 |

**Inspected:** `task.md:1-34`, covering the handler and all supplied facts. **Looked for:** signature verification, forgery and replay, concurrency and idempotency, partial failure, event types, retention against retries, deadlines, input validation, pre-authentication resource use, secret handling, observability, test validity. **Not available or skipped:** execution; `load_secret`, `db`, `ledger`; framework, proxy and TLS configuration; deployment topology; external provider documentation. No embedded instructions aimed at the reviewers were found.

## 6. Unresolved disagreements and remaining blind spots

- No unresolved persona disagreement is recorded. The synthesis ruling on conflicts, the merged patch, D5 and the deferred-refund oracle were not persona-reviewed.
- Material unknowns: ledger atomicity and failure contract (G1, F-15); provider id and refund semantics (F-14); refund policy (F-10); the provider's actual byte format (F-04); monitoring outside the handler (F-09); server body limits (F-07).
- Shared-family limitations may apply, since the model mix was not recorded.
