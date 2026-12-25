# Review: payment webhook handler

## Verdict

**Do not switch it on.** As written, it credits failed and refunded payments, it can credit one payment more than once, and it is likely to reject the provider's genuine events. This is a source-only review. Nothing was run or changed.

## Must fix before going live

**Ship these fixes together.** If the signature check is rejecting real events, fixing it alone would let them through to the other defects and expose live balances.

### 1. Failed and refunded payments add money

`type` is never read, so every new event with an accepted signature reaches `ledger.credit`, and the customer can spend the result at once.

- `payment.failed` credits money that was never received.
- `payment.refunded` credits the amount again instead of taking it back. Amounts are never negative, so a $50 payment followed by its refund leaves $100 of balance.

**Fix:**
- Credit only on `payment.succeeded`.
- Acknowledge `payment.failed` without touching the balance.
- Debit on `payment.refunded`, exactly once. If refund handling is not ready, store the refund durably for follow-up before returning 200. Returning 200 and dropping it loses it.
- Never credit an unknown type. Raise an alert and do not silently acknowledge it. Returning a non-2xx status keeps the provider retrying, but only for up to 3 days. To keep the event longer, store it durably, after which returning 200 is safe.

### 2. The signature is checked against the wrong bytes

The provider signs the body as sent. The handler parses it and signs `json.dumps(event)`, which can differ in spacing, non-ASCII escaping or number formatting. If the provider sends compact JSON, for example, every genuine event gets a 401, is retried for up to 3 days, and is then lost: the customer pays and is never credited.

The team's test does not rule this out. They built and signed the events in Python, so if the bodies came from `json.dumps` with default settings, they match by construction.

**Fix:** compute the HMAC over the raw body, and parse only after it verifies. This also stops unauthenticated input from reaching the JSON parser. Compare with `hmac.compare_digest` instead of `!=`, to avoid a timing leak.

### 3. One event can be credited more than once

Checking, crediting and marking are three separate steps.

- **Simultaneous copies:** both can pass `event_seen` before either calls `mark_seen`, and both credit. The provider says this can happen.
- **Partial failure:** the credit succeeds, then `mark_seen` fails or the process dies. The retry credits again.
- **Slow requests:** if the first attempt takes more than 5 seconds, a retry can arrive while it is still running.

**Fix:** the ledger must record the event `id` under a unique constraint **in the same transaction** as the balance change. If `ledger` is a separate service, it has to accept the event `id` as an idempotency key and enforce that atomically. If it can do neither, keep the handler off until single crediting has been designed another way.

A duplicate of a committed event should change nothing and return 200. A simultaneous duplicate must not report success until the first attempt has committed. An in-process lock does not cover several handler copies or a crash. Marking the event before crediting is not enough either: if the credit then fails, the retry is skipped and the payment is lost.

### 4. Duplicate records expire too soon

The records are deleted after 24 hours, but retries run for up to 3 days. If a credit succeeds but its 200 is late or lost, a retry after cleanup credits again. A captured signed request could also be replayed then, since the handler has no other age or replay check.

**Fix:** keep the event `id` with the ledger entry permanently, outside the cleanup job. Keeping it for just over 3 days would cover the retry schedule, but not replays, and the facts set no time limit on other duplicate deliveries.

## Suggested shape

This sketch is untested. `ledger.apply_once` does not exist in the supplied code and has to be built as described in fix 3, including for debits. `db` stays in the signature but is no longer used.

```python
async def handle_webhook(request, db, ledger):
    body = await request.body()
    signature = request.headers.get("X-Signature", "")
    expected = hmac.new(SECRET, body, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(signature.encode(), expected.encode()):
        return 401

    event = json.loads(body)
    kind = event["type"]
    if kind == "payment.succeeded":
        delta = event["amount_cents"]
    elif kind == "payment.refunded":
        delta = -event["amount_cents"]
    elif kind == "payment.failed":
        return 200
    else:
        return 500  # unknown type: also raise an alert

    await ledger.apply_once(event["id"], event["account_id"], delta)
    return 200
```

If any event IDs already recorded through `db.mark_seen` belong to real credits, carry them over to the ledger before switching.

## To settle for refunds

- **Money already spent:** decide whether the balance may go negative. If the ledger rejects or clamps the debit, record what is owed elsewhere. A debit that simply keeps failing is dropped once retries run out.
- **Order:** do not assume a payment's success event arrives before its refund, especially while the success is still being retried.
- **Amount:** confirm that `amount_cents` on a refund is the amount of that refund. If it is a running total, several partial refunds would over-debit.

## Tests to pass before switching on

The three existing tests show only that self-built success events, each sent once, are credited.

1. A request captured byte for byte from the provider's test mode is accepted. If there is no test mode, use raw bytes in the provider's exact format, including non-ASCII text if it can send that.
2. A tampered body, a missing signature and a wrong signature get 401 and change nothing. A malformed body with a bad signature also gets 401.
3. Each of the three types has the right effect on the balance, including a refund after the money is spent and a refund that arrives before its payment.
4. The same event sent twice in sequence, and twice at the same moment (to separate handler copies if you run several), changes the balance once.
5. A failure injected around the ledger write, followed by a retry, changes the balance exactly once.
6. A redelivery after the cleanup job has run changes nothing.
7. Responses stay within 5 seconds under expected load. If you move the work to a queue, store the event durably before returning 200.

## Still unknown

- **Whether `db` and `ledger` share a database.** Sharing one would not by itself fix anything, since the calls still need to be in one transaction. The answer affects how you build fix 3.
- **How many handler copies will run.** The fix does not depend on it, as long as uniqueness is enforced in storage.
