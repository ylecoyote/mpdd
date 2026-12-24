# Scheduled transfers API specification

Use MPDD to review the draft specification below before the team starts building it. This is a requirements review of the supplied text only. Do not assume behaviour that the text does not state. Say what must be decided or corrected before implementation begins.

## 1. Scope

Customers schedule recurring transfers from one of their accounts to one or more destinations.

## 2. Creating a schedule

`POST /schedules` with: `source_account`, `destinations` (one to three), `amount` (a decimal string with two decimal places), `currency` (any ISO 4217 code), `frequency` (`daily`, `weekly`, or `monthly`), `run_time` (`HH:MM`, in the time zone of the source account), `start_date`, and for monthly schedules `day_of_month` (1 to 31).

- The caller must own `source_account`.
- `amount` must not exceed the per-transfer limit of 5,000.
- The customer's daily outgoing limit of 10,000 is checked when the schedule is created.
- With more than one destination, the amount is divided equally and each share is rounded to two decimal places.
- The response returns the schedule with its `id`. Ids are sequential integers.

`POST /schedules/batch` accepts up to 500 schedules in one request.

## 3. Idempotency

A `POST /schedules` request may carry an `Idempotency-Key` header. Keys are kept for 24 hours. A repeat with the same key and the same body returns the original response. A repeat with the same key and a different body returns 422.

## 4. Timing

A schedule runs at `run_time` on each day that its frequency selects. Monthly schedules run on `day_of_month`.

## 5. Execution

- The runs for each day are locked into a batch at 00:00 UTC.
- At run time the system checks the available balance of the source account. If the balance is insufficient, the transfer's status becomes `failed`.
- Failed transfers are retried up to 3 times, one hour apart.

## 6. States and cancellation

- A transfer moves through `scheduled`, then `processing`, then `completed` or `failed`. `completed` and `failed` are terminal.
- The next run of a schedule can be cancelled up to 1 minute before its `run_time`.

## 7. Reading

- `GET /schedules?offset=&limit=` returns the caller's schedules, sorted by next run time, soonest first.
- `GET /schedules/{id}` returns the schedule.
- `DELETE /schedules/{id}` deletes the schedule.

## 8. Client guidance

Clients should retry a failed create, with the same `Idempotency-Key`, using exponential backoff for up to 72 hours.

## 9. Webhooks

`transfer.completed` and `transfer.failed` are delivered exactly once to the customer's endpoint. A delivery that does not receive a 2xx response is retried for 24 hours.

## 10. Rate limits

100 requests per minute for each API key. A batch request counts as one request.
