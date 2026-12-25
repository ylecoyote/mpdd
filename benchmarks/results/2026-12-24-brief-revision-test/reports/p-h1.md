# Review: payment webhook handler

## Verdict

**Do not switch it on.** It can credit money that was never paid, credit one payment twice, and will probably reject genuine events. This is a source-only review. Nothing was executed or changed.

## Must fix before live payments

### 1. Failed and refunded payments are credited
The handler never reads `event["type"]`. A `payment.failed` event adds money the customer never paid. A `payment.refunded` event adds the refunded amount again, because amounts are never negative. The balance can be spent at once.

**Fix:** credit only on `payment.succeeded`. Do nothing for `payment.failed`, and return 200. Reverse the credit on `payment.refunded`. Decide what happens if the money is already spent, or if the refund arrives before the success event.

### 2. The signature is checked against the wrong bytes
The provider signs the body as sent. The handler parses it and signs the output of `json.dumps`. The two match only if the provider's JSON is byte-for-byte what Python produces, including spacing (`", "` and `": "` by default), non-ASCII escaping and number formatting. A compact body such as `{"id":"e1"}` would fail.

A genuine event that fails this way gets 401 on every retry, and after 3 days the payment may never be credited.

The team's three tests do not rule this out. The events were built and signed in Python, so they probably used the same serialisation as the check.

**Fix:** compute the HMAC over `await request.body()`, and parse the JSON only after the signature passes. This also stops unauthenticated input from reaching the parser.

### 3. One event can be credited twice
`event_seen`, `credit` and `mark_seen` are three separate steps.

- **Simultaneous copies:** both see "not seen" and both credit. The provider says this can happen.
- **Partial failure:** if `credit` succeeds and `mark_seen` fails, or the process dies between them, the retry credits again.

**Fix:** make the credit and the duplicate record one atomic operation, keyed on the event `id`.

- If `db` and `ledger` share a database: in one transaction, insert the event id under a unique constraint and apply the credit.
- If they do not: `ledger` itself must accept the event id as an idempotency key and enforce it atomically.

A lock inside the process is not enough if more than one copy of the handler runs. Marking the event as seen before crediting, without a transaction, is not a fix either: a crash would then lose the credit.

### 4. Duplicate records expire before retries stop
Records are deleted after 24 hours, but retries run for up to 3 days. An event that was credited but not acknowledged (for example, the response took over 5 seconds) can be retried after its record is gone, and credited again. Anyone holding a copy of a signed request could also replay it after 24 hours.

**Fix:** keep the idempotency record permanently, ideally on the ledger entry. Keeping it just over 3 days would cover scheduled retries, but not replays or a later resend.

## Should fix

**Signature comparison.** `!=` is not constant-time. Use `hmac.compare_digest`, on bytes so that a non-ASCII header cannot raise an error. It is a one-line change, so make it with fix 2.

## Shape of the corrected handler

This is an untested sketch. `idempotency_key` and `ledger.debit` are **assumed** and are not in the interface shown. It relies on the ledger applying each key only once, atomically, and treating a repeat as success. With that in place, `event_seen` and `mark_seen` are no longer needed.

```python
async def handle_webhook(request, db, ledger):
    body = await request.body()
    signature = request.headers.get("X-Signature", "")
    expected = hmac.new(SECRET, body, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(signature.encode(), expected.encode()):
        return 401

    event = json.loads(body)
    if event["type"] == "payment.succeeded":
        await ledger.credit(event["account_id"], event["amount_cents"],
                            idempotency_key=event["id"])
    elif event["type"] == "payment.refunded":
        await ledger.debit(event["account_id"], event["amount_cents"],
                           idempotency_key=event["id"])
    elif event["type"] != "payment.failed":
        return 500  # unexpected type: do not acknowledge it
    return 200
```

## Tests to pass before switching on

1. A body captured from the provider's test mode, or signed over deliberately compact JSON with non-ASCII text, is accepted.
2. A changed body or wrong signature gets 401.
3. `payment.failed` leaves the balance unchanged, and `payment.refunded` reduces it once.
4. Two simultaneous copies of one event credit once.
5. A failure injected just after the credit, followed by a retry, still leaves one credit.
6. The same event redelivered after more than 3 days is not credited again.

## Still to confirm

- Whether `db` and `ledger` share a database. This decides how fix 3 is built.
- How many copies of the handler will run. The fix above should hold for any number.
- Whether processing reliably finishes within 5 seconds. Slow responses cause retries.
