# Larrynator 3: patch delta (Proposed, not applied, not executed)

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
    if result == "rejected":
        return await park("ledger_rejected")
    log.error("ledger result %r for event %s", result, event_id)   # includes "conflict"
    return 500
```

- **Ledger contract:** `apply_event(*, event_id, account_id, delta_cents, kind)`. One transaction writes the balance change and a never-deleted unique `event_id`. Results: `applied`; `duplicate` (same id, identical fields, no change); `conflict` (same id, different fields, no change, alert); `rejected` (permanent, nothing written). Transient failure raises. If a commit's outcome is lost, redelivery returns `duplicate`.
- **Transitions:**

| Case | Status |
|---|---|
| Bad signature | 401 |
| Applied, duplicate, failed | 200 |
| Refund, unknown type, malformed, invalid, rejected: parked | 200 |
| Park or ledger failure, conflict, unrecognised result | 500 |

- **Gates:** compact non-ASCII signed bytes (must fail on current code) plus a real provider delivery; concurrent copies across two processes; lost reply after commit; redelivery after 25 h; same id with changed amount; park failure gives 500; reversed refund/success order. `event_seen`, `mark_seen` and their cleanup leave the money path. Refund parking still needs the business to accept the spendable window.

**Adjudications:** no disagreement. A reused refund id (F-14) stays visible: the refund is parked before the ledger is called. A later `apply_event` refund path would report it as `conflict`. **New findings:** none.
