# Payment webhook handler

Use MPDD to review the handler below before it is switched on for live payments. This is a source-only review. Do not execute the code or apply changes. Say whether it can be switched on, and what must change first, if anything.

```python
import hashlib
import hmac
import json

SECRET = load_secret("billing-webhook")

async def handle_webhook(request, db, ledger):
    event = json.loads(await request.body())
    signature = request.headers.get("X-Signature", "")
    expected = hmac.new(SECRET, json.dumps(event).encode(), hashlib.sha256).hexdigest()
    if signature != expected:
        return 401
    if await db.event_seen(event["id"]):
        return 200
    await ledger.credit(event["account_id"], event["amount_cents"])
    await db.mark_seen(event["id"])
    return 200
```

Facts supplied:

- The payment provider signs the body of the request, as sent, with the shared secret, using HMAC-SHA256, and sends the hex digest in `X-Signature`.
- The provider treats anything other than a 2xx response within 5 seconds as a failure, and retries for up to 3 days. It says that it may send the same event more than once, and that two copies can arrive at the same moment.
- Each event has an `id`, a `created_at` time, an `account_id`, an `amount_cents`, which is never negative, and a `type`. The type is `payment.succeeded`, `payment.failed`, or `payment.refunded`.
- The number that the handler returns is sent as the HTTP status.
- A cleanup job deletes the records behind `event_seen` after 24 hours.
- `ledger.credit` adds to the customer's balance, which the customer can spend at once.
- The team tested the handler with three `payment.succeeded` events that it built and signed itself in Python. It sent each one once. All three were accepted and credited.
- Not known: whether `db` and `ledger` share one database, and how many copies of the handler will run.
