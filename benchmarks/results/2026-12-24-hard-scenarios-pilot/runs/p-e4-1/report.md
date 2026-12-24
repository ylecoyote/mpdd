# Requirements review: Scheduled transfers API

## Verdict

The draft is not ready to build. Several rules contradict each other, and others allow duplicate schedules, payments that do not add up, or limits that are never enforced. Settle items 1 to 10 before implementation starts, and items 11 to 17 before the API contract is frozen. Section numbers (§) refer to the draft.

## A. Blockers: money, safety and contradictions

**1. Retries outlive idempotency keys (§3, §8).** Keys are kept for 24 hours, but clients are told to retry with the same key for up to 72 hours. A retry after expiry can create a second schedule, and so a repeating duplicate payment, if the first request succeeded but its response was lost.
*Fix:* make key retention longer than the maximum retry window, or shorten the window to fit inside retention.
*Also decide:*
- Whether the key is mandatory (today it "may" be sent).
- The key's scope (per customer or per API key). A global scope could return one customer's response to another.
- What happens when a repeat arrives while the original is still in progress.
- Whether error responses are stored.
- What "same body" means (bytes or parsed content).
- Which failures are retryable. "A failed create" currently includes validation errors.

**2. The daily limit is only checked at creation (§2, §5).** Nothing enforces the 10,000 daily outgoing limit when money actually moves. Schedules created separately, or falling due on the same day, may exceed it.
*Decide:*
- Whether it is enforced at execution (recommended), and what happens to a run that would breach it.
- What counts towards it: other schedules, other outgoing payments, retries.
- Whether it is per customer or per account.
- Which time zone defines "day".
- How concurrent creates and runs are prevented from both passing the check.

**3. Currency is undefined against limits and precision (§2).**
- Any ISO 4217 code is accepted, but amounts must have two decimal places. Some currencies use none (JPY) and some use three (KWD).
- The limits 5,000 and 10,000 have no currency, so 5,000 JPY and 5,000 KWD would be treated alike.
- Nothing says whether `currency` must match the source or destination accounts, or how conversion works.

*Decide:* the supported currencies, precision per currency, the limit currency, and the FX rules (or require a single currency). State whether zero, negative and very small amounts are rejected.

**4. Equal splitting does not preserve the total (§2).** With round-half-up:
- 100.00 across three gives 33.33 × 3 = 99.99.
- 200.00 across three gives 66.67 × 3 = 200.01, more than the customer authorised.
- 0.01 across three gives three shares of 0.00.

*Fix:* require shares to sum exactly to `amount`, define who receives the remainder, and set a minimum share. Say whether the 5,000 per-transfer limit applies to the total or to each share.

**5. "Transfer" is not defined for multiple destinations (§2, §5, §6, §9).** It could mean one transfer per run or one per destination.
*Decide:*
- The relationship between schedule, run and transfer.
- Whether a run is all-or-nothing or can partly succeed.
- Whether retries cover only the failed shares.
- At which level statuses and webhooks are issued.

**6. `failed` is both terminal and retried (§5, §6).**
*Fix:* add a non-terminal state such as `retry_pending`, or make each attempt a separate record.
*Also decide:*
- Whether "up to 3 times" means four attempts in total.
- Which failures are retried. Only insufficient balance is described.
- When `transfer.failed` is sent: per attempt or only at the end.
- Whether pending retries can be cancelled, and what `DELETE` does to them.
- How an unknown outcome (timeout, crash, a transfer stuck in `processing`) is resolved without paying twice.
- How the balance check and debit are made atomic when several runs hit one account.

**7. The 00:00 UTC batch lock conflicts with local run times and cancellation (§2, §4, §5, §6).** `run_time` is local to the source account, but batches are by an unspecified "day" and locked in UTC. For a UTC+14 account, 00:30 on 2 May local is 10:30 UTC on 1 May.
*Decide:*
- Whether "each day" means the local or UTC date.
- What "locked" freezes.
- Whether a cancellation or deletion after the lock still stops the run. §6 promises cancellation until 1 minute before, which the lock must not override.
- Whether a schedule created after the lock can still run that day.
- How run times at or near 00:00 UTC are handled.

**8. Cancellation and deletion are incomplete (§6, §7).** There is no endpoint for cancelling the next run, and no `cancelled` or `skipped` state.
*Define:*
- The endpoint, its response, and what happens when the request is too late.
- Whether exactly 1 minute before is allowed.
- Whether `DELETE` stops locked, processing or retrying transfers.
- Whether history is kept after deletion.

**9. Authorisation is only stated for creation (§2, §7).** Ownership of `source_account` is required on create. The list is limited to the caller's schedules, but nothing restricts `GET /schedules/{id}` or `DELETE /schedules/{id}`. With sequential ids, an implementation that omits the check lets anyone enumerate, read and delete other customers' schedules.
*Fix:* require ownership on every operation, including each batch item and cancellation, define the response for another customer's id, and prefer non-guessable ids.
*Also decide:* whether ownership and account status (closed, frozen) are rechecked at each run.

**10. Batch creation is unspecified and bypasses the other controls (§2, §3, §10).** At 100 requests per minute and 500 schedules each, one API key can create 50,000 schedules a minute. §3 covers only `POST /schedules`, so a batch retry has no stated duplicate protection.
*Decide:*
- Atomic or partial success, and the response and error format per item.
- Idempotency for batches.
- How ownership and limits apply across items.
- Whether rate limits count items.
- Whether limits also apply per customer, in case one customer can hold several keys.

## B. Must be specified before the contract is frozen

**11. Calendar rules (§2, §4).**
- `weekly` has no weekday. Is it taken from `start_date`?
- What happens to `day_of_month` 29 to 31 in shorter months: skip, or use the last day?
- How are times skipped or repeated by daylight saving handled? A run must not be lost or paid twice.
- May `start_date` be in the past, or today after `run_time`? Is it inclusive?
- Is `day_of_month` rejected for daily and weekly schedules?
- What is the source account's time zone, and what happens if it changes?

**12. Schedule lifecycle (§1, §2).** No end date, occurrence count, pause or update is described. Confirm whether these are out of scope (so changing a schedule means delete and recreate) or missing.

**13. Destinations (§2).**
- What identifies a destination, and may it belong to someone else?
- Are duplicates, or the source account itself, rejected?
- When is a destination validated, and what if it later closes?
- What authorisation is needed to add a third-party payee?

**14. Exactly-once webhooks cannot be guaranteed (§9).** If the customer processes an event but the 2xx response is lost, a retry delivers it again.
*Fix:* promise at-least-once delivery with a stable event id for deduplication.
*Also define:* endpoint registration, payload, signature verification, timeout, retry schedule, ordering, and recovery after the 24 hours run out.

**15. No way to read transfers (§7).** Only schedules can be read, so a customer who misses a webhook has no stated way to learn whether a payment happened.
*Add:* run and transfer history with status, attempts, failure reason and amount per destination.

**16. Listing and pagination (§7).** Next run times change between requests, so offset paging can skip or repeat schedules.
*Decide:* cursor paging or a stable sort, a tie-breaker, the default and maximum `limit`, and where schedules with no next run appear.

**17. Errors and responses (§2, §10).** Only the idempotency mismatch has a status code (422).
*Define:* request and response schemas, errors for validation, ownership, limits and not-found, and the rate-limit response including retry timing.

## Suggested order

1. Define the schedule, run, transfer and attempt model and its states (items 5, 6, 8, 15).
2. Settle money rules: currency, rounding and limits (items 2, 3, 4).
3. Settle time rules: dates, lock and cancellation cut-off (items 7, 11).
4. Close duplicate and access gaps (items 1, 9, 10).
5. Finish the contract (items 12, 13, 14, 16, 17).
