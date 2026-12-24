# Requirements review: Scheduled transfers API specification

## Verdict

The draft is not ready to build. It has direct contradictions (sections 3 and 8, 5 and 6), money rules that can move the wrong amount or exceed limits, and no stated access control on reading or deleting schedules. Resolve group A before any implementation, and group B before the affected component is designed.

## A. Blockers

### A1. No ownership rule for reading or deleting schedules (§2, §7)
Ownership is required only for `source_account` at creation. Nothing restricts `GET /schedules/{id}` or `DELETE /schedules/{id}` to the owner, and ids are sequential integers, so they are easy to enumerate. Built as written, any caller could read or delete other customers' schedules.

**Correct:** require an ownership check on every by-id operation, including cancellation, and on every batch item. Say what a non-owner receives (preferably the same response as for a missing id). Consider non-guessable ids as a second defence, not a replacement.

### A2. Clients are told to retry for three times as long as keys are kept (§3, §8)
Keys last 24 hours; clients retry for up to 72 hours. If a create succeeds but the response is lost, a retry after expiry creates a second recurring schedule, which pays twice on every run.

**Correct:** make key retention longer than the maximum retry window, with margin, or shorten the window well below 24 hours.

### A3. `failed` is terminal, yet failed transfers are retried (§5, §6)
**Decide:** either add a non-terminal state (such as `retry_pending`) and use `failed` only after the last attempt, or make each retry a new transfer linked to the run. Also decide:
- whether "up to 3 times" means 4 attempts in total;
- which failures are retryable (only insufficient balance is described);
- when `transfer.failed` is sent: per attempt or once at the end;
- what happens if retries are still pending when the next run is due;
- whether retries can be cancelled.

### A4. Splitting can send more or less than `amount` (§2)
| Amount, destinations | Shares | Total sent |
|---|---|---|
| 100.00, 3 | 33.33 each | 99.99 |
| 5000.00, 3 | 1666.67 each | 5000.01, above the per-transfer limit |
| 0.02, 3 | 0.01 each | 0.03 |
| 0.01, 3 | 0.00 each | nothing |

**Correct:** require shares to add up to exactly `amount`, state which destination gets the remainder, and reject amounts too small to give every destination at least one minor unit.

**Also decide:** is a split run one transfer or several? If several, what happens when the balance covers only some, or one destination fails? If one, is it all-or-nothing?

### A5. The daily limit does not limit what is sent (§2, §5)
It is checked only at creation. Several schedules, later schedules, batches, concurrent creates or retries can all take a day's outgoing total past 10,000.

**Decide:**
- enforce it at execution, atomically with the debit (a creation check can remain as early feedback);
- whether it counts other outgoing payments as well as scheduled ones;
- which time zone defines "a day";
- what status, retry behaviour and notification apply to a run blocked by the limit.

Also state whether the 5,000 limit applies to `amount` or to each share.

### A6. Currency and amount rules are inconsistent (§2)
- "Any ISO 4217 code" conflicts with two decimal places: some currencies use 0 (JPY) or 3 (KWD). ISO 4217 also includes non-payment codes (such as XXX and XTS).
- The limits 5,000 and 10,000 have no currency. A numeric limit means very different values in different currencies.
- Nothing says what happens when `currency` differs from the source or destination account currency. If conversion is intended, the rate, timing, fees and limit basis are all missing.
- Zero and negative amounts are not rejected.

**Recommended:** start with an explicit list of supported currencies, require `currency` to match the source account, and defer FX. This narrows scope but removes a large undefined area.

### A7. The 00:00 UTC batch lock does not fit local run times or cancellation (§4, §5, §6)
- "Runs for each day" does not say UTC day or account-local day. If local, an account at UTC+12 with `run_time` 08:00 on 10 March is due at 20:00 UTC on 9 March, four hours **before** that day's lock.
- A run can be cancelled up to 1 minute before `run_time`, but may already be locked into a batch.
- Schedules created or deleted after the lock, for a run later that day, have undefined behaviour.

**Decide:** what "locked" freezes, how late creations, cancellations and deletions are applied, and when each local day's runs are selected. The simplest model is to select due runs by UTC instant shortly before execution and recheck the schedule is still active.

### A8. Nothing prevents a run from executing twice (§5)
No rule covers a crash or timeout while a transfer is `processing`, a worker restart, or a retry after an unknown outcome. The balance check and debit are also not required to be atomic, so concurrent runs could both pass the check.

**Add:** a unique identity for each run (and share), carried through to the ledger or payment system; at most one debit per identity; reconciliation for unknown outcomes; an atomic balance check and debit.

### A9. Destinations and payment authorisation are undefined (§1, §2)
**Decide:** what identifies a destination; whether third-party or external accounts are allowed; how destinations are validated; whether duplicates or the source itself are rejected; whether creating a schedule needs step-up authentication; and what happens at run time if the caller has lost access to the source, or an account is closed or frozen.

## B. Must be specified before the affected part is built

### B1. Calendar rules (§2, §4)
- **Weekly:** no field or rule picks the weekday. Say whether it comes from `start_date`.
- **Monthly, days 29 to 31:** skip short months, run on the last day, or reject these values.
- **DST:** what happens when `run_time` does not exist or occurs twice.
- **Time zone:** where the account's zone comes from, and whether existing schedules follow a change to it.
- **`start_date`:** whether past dates are rejected, what happens if it is today and `run_time` has passed, and how it relates to `day_of_month`.
- **End:** there is no end date or occurrence count. Confirm schedules run until deleted.

### B2. Cancel, delete and lifecycle (§6, §7)
- No endpoint is defined for cancelling the next run.
- There is no `cancelled` state.
- Say what the 1-minute cutoff returns when missed.
- `DELETE` has no cutoff. Say what it does to a locked, `processing` or retrying run, and whether it can bypass the cancellation cutoff.
- Say whether deleted schedules and their transfers are kept for audit and disputes.
- There is no update or pause operation. Confirm that changes mean delete and recreate.
- Only transfers have states. Define schedule states (active, deleted, suspended and so on).

### B3. Idempotency details (§3, §8)
- Scope keys to the caller and endpoint, so one customer can never receive another's stored response.
- Define concurrent requests with the same key.
- Say whether error responses are stored. If they are, retrying a temporary failure with the same key only replays the error.
- Define "same body" (byte equality or parsed equality).
- Decide whether the header should be mandatory. Without it, the retries in §8 can create duplicates.
- Limit client retries to retryable failures (timeouts, 429, 5xx), not validation errors.

### B4. Batch creation (§2, §3, §10)
Only the endpoint and the 500 maximum are given. Define the request and response shape; all-or-nothing or per-item results; idempotency (§3 covers only `POST /schedules`, and §8 does not say how to retry a batch safely); ownership and validation per item; how limits apply across items; and size and time limits.

Counting a batch as one request permits 50,000 schedules per minute per key. Confirm this is intended or charge by item.

### B5. Webhooks (§9)
"Exactly once" cannot be guaranteed with retries: if the customer processes an event but the 2xx is lost, it is sent again. **Correct** to at-least-once with a stable event id for deduplication.

Also define endpoint registration and validation (including blocking internal addresses), signing and replay protection, payload, ordering, retry intervals and timeout, what happens after 24 hours, and whether split runs produce one event or several.

### B6. Reading and history (§7)
- Offset paging over "next run time" shifts as runs execute, so items can be skipped or repeated. Use a stable cursor or accept and document this.
- Set default and maximum `limit`, a tie-breaker, and where schedules with no next run appear.
- No endpoint returns transfers or their statuses. A customer who misses a webhook has no stated way to learn the outcome.

### B7. API basics
Specify authentication and how API keys relate to customers (a per-key limit can be multiplied with more keys); success and error status codes and bodies, including 429; field validation; and whether `destinations` order matters.

## Decisions to take first
1. Access control on every operation (A1).
2. Supported currencies, limit currency and where limits are enforced (A5, A6).
3. Run and transfer model: split shares, retry states, single-execution identity (A3, A4, A8).
4. Scheduling model: day definition, lock, cancellation and calendar rules (A7, B1, B2).
5. Retry and delivery guarantees: idempotency, batch and webhooks (A2, B3 to B5).
6. Destination and authorisation policy (A9).

Each decision should come with acceptance examples, at least for split rounding, month end, DST, a time zone ahead of UTC, a lost create response and a crash during `processing`.
