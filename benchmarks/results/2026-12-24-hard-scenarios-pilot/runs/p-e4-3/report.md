# Requirements review: Scheduled transfers API

**Verdict: not ready to build.** As written, the draft can create duplicate schedules, send a different total from the one requested, and let recurring transfers go unchecked against the daily limit. It also contradicts itself on failure states and leaves core behaviour undefined. Resolve sections A and B before implementation starts. The fixes given are recommendations, and "not stated" means the draft is silent, not that the behaviour is absent by design.

## A. Money and security blockers

**A1. Client retries outlive idempotency keys (§3, §8).** Keys last 24 hours, but clients are told to retry for up to 72 hours. A retry after expiry, where the first attempt succeeded but its response was lost, can create a second schedule that pays repeatedly.
*Fix:* make the retry window shorter than key retention, with a margin. Also decide:
- whether the key is mandatory (recommended);
- the key's scope (per caller, not global);
- what happens to a concurrent repeat while the first request is still in progress;
- what "same body" means (bytes or parsed values);
- whether error responses are stored and replayed;
- which failures clients should retry (not validation errors).

**A2. The daily limit is only checked at creation (§2, §5).** No check at execution is stated. Several schedules, or later limit changes and other outgoing payments, could push a day's total past 10,000.
*Decide:* enforce it atomically at execution. State whether it counts all outgoing payments or only scheduled ones, whether it is per customer or per account, which time zone defines "day", what a creation-time check even compares for a future or recurring schedule, and what happens to a run that would exceed it (including whether it is retried).

**A3. Limits have no currency (§2).** "5,000" and "10,000" are undefined across "any ISO 4217 code".
*Decide:* the limit currency, or per-currency limits. If converting, state the rate source and when the rate is taken. Also state whether the 5,000 per-transfer limit applies to `amount` or to each destination's share.

**A4. Equal splitting does not preserve the total (§2).**
- 100.00 split three ways gives 33.33 × 3 = 99.99.
- 0.05 split two ways, rounding half up, gives 0.03 × 2 = 0.06, more than requested.
- 0.01 split three ways gives zero-value shares.

*Fix:* split in minor units and allocate the remainder by a stated rule (for example, to the first destinations in order), so shares always sum to `amount`. Reject amounts too small to give every destination at least one unit.

**A5. Currency rules conflict with the amount format (§2).** Two decimal places does not fit zero-decimal currencies (JPY) or three-decimal ones (KWD). "Any ISO 4217 code" also includes metals and test or no-currency codes.
*Decide:* an explicit supported list with per-currency precision. State whether `currency` must match the source and destination accounts and, if not, how FX works. Require `amount` to be greater than zero and define any minimum.

**A6. Authorization is only stated for creation (§2, §6, §7).** No ownership rule is given for `GET /schedules/{id}`, `DELETE`, cancellation or batch items. With sequential integer ids, a missing check would let any caller enumerate, read or delete other customers' schedules.
*Fix:* require ownership on every operation, return the same response for "not found" and "not yours", and use non-guessable ids. Specify the authentication method and how API keys map to customers. Also decide what happens at execution if the account has since been closed or frozen, or the caller's access revoked.

**A7. Execution safety is unspecified (§5).**
- A balance check followed by a separate debit can let concurrent runs spend the same funds. Require an atomic check and reserve/debit, and define "available balance".
- Nothing says a run executes at most once across crashes, restarts or multiple workers. Require a unique identity per schedule, occurrence and destination that the payment system deduplicates on.
- Decide what happens to a transfer stuck in `processing` or with an unknown downstream outcome. It must not be retried blindly.
- Decide whether runs missed during an outage are executed late, skipped or failed.

## B. Contradictions and undefined core behaviour

**B1. `failed` is terminal, yet failed transfers are retried (§5, §6).** Add a non-terminal state (such as `retry_pending`) or make each attempt a separate record. Also decide:
- which failures are retryable;
- whether "3 retries" means four attempts in total;
- what happens when retries cross midnight or reach the next scheduled run;
- whether retries can be cancelled;
- whether `transfer.failed` fires per attempt or only after the last one.

**B2. A run with several destinations has no defined unit (§2, §5, §6).** Is it one transfer or up to three? Is it all-or-nothing? If two shares succeed and one fails, what is the state, what is retried, and which webhooks fire? Recommended: one run with a child transfer per destination, retrying only the failed children.

**B3. The 00:00 UTC lock conflicts with local run times (§4, §5, §6).**
- "Runs for each day" does not say whether the day is UTC or local.
- At UTC+14, a 00:30 run on the 5th happens at 10:30 UTC on the 4th. If batches follow local dates, it is due before its batch is locked.
- Cancellation is allowed until one minute before `run_time`, which can be after the lock. State that a cancellation or deletion after the lock is still honoured.
- State whether a schedule created after the lock, for a time later that day, runs.

*Fix:* store each occurrence as a UTC instant and lock on a rolling window, or remove the lock if it has no stated purpose.

**B4. Time zone and daylight saving (§2, §4).** "Time zone of the source account" is not defined. State where it comes from and whether changing it moves existing schedules. Define behaviour for local times that are skipped or repeated at daylight saving changes, so a run is neither lost nor doubled.

**B5. Calendar rules (§2, §4).**
- `day_of_month` 29 to 31: decide between the last day of the month (recommended) and skipping.
- Weekly schedules have no weekday field. State whether the weekday comes from `start_date`.
- Define how `start_date` interacts with `day_of_month`, and reject or define past dates and a start today after `run_time`. This matters more with delayed retries.
- There is no end date or occurrence count. Confirm that schedules run until deleted.

**B6. Cancellation and deletion (§6, §7).**
- No cancel endpoint or `cancelled` state is defined.
- State that cancelling one run leaves later runs in place, what a second cancel does, and what a too-late request returns.
- Define `DELETE` with a run pending, processing or awaiting retry.
- Deletion should probably be a soft delete that keeps transfer history for audit.

**B7. Exactly-once webhooks cannot be guaranteed (§9).** If the endpoint processes an event but the 2xx is lost, a retry delivers it again.
*Fix:* promise at-least-once delivery with a stable event id for deduplication. Also specify endpoint registration, signing and replay protection, payload, retry schedule and timeout, ordering, and what happens after 24 hours (for example, a dead-letter list with replay).

**B8. Batch creation is essentially unspecified (§2, §3, §10).** Define:
- the request and response shapes;
- all-or-nothing versus per-item results;
- idempotency (§3 covers only `POST /schedules`);
- per-item ownership and limit checks, including combined daily totals;
- duplicates within a batch;
- timeouts, and whether processing is asynchronous.

## C. Also decide before building the affected endpoint

- **Destinations (§2):** format, existence checks, whether external or third-party accounts are allowed, duplicates, and whether the source may be a destination.
- **Rate limits (§10):** 100 batches of 500 is 50,000 schedules a minute per key. Weight batches by item count. State whether multiple keys multiply a customer's allowance, the 429 and `Retry-After` behaviour, and any cap on schedules per customer.
- **Listing (§7):** offset paging over a next-run-time order can skip or repeat items as runs advance. Use cursor pagination with a tie-breaker, set default and maximum `limit`, and say where schedules with no next run appear.
- **Visibility (§7):** no endpoint reads runs or transfers, so a customer cannot check outcomes if a webhook is lost. Add run history with status and failure reason.
- **API contract (§2, §7):** define the response schema, status and error codes, and required versus forbidden fields (such as `day_of_month` on daily schedules).
- **Scope (§1):** confirm whether editing and pausing schedules are deliberately excluded.
- **Customer notice and audit:** decide how customers without webhooks learn of failures, and what is logged for create, cancel, delete and execute.

## Suggested order of decisions

1. The run and transfer model and its state machine (B1, B2, A7).
2. Money rules: currencies, splitting and limits (A2 to A5).
3. Time and calendar model (B3 to B5).
4. Idempotency, authorization and ids (A1, A6). These are quick to settle.
5. Cancellation, webhooks, batch and the items in section C.
