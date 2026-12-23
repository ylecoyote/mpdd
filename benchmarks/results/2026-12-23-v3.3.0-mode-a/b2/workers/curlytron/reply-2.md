# Curlytron: Iteration 2 (Lock 1: F-04 with F-16)

- **Larrynator is right about crashes, with one exception.** Recovery needs a durable intent and an actor other than the handler, but a caller that durably keeps its request and retries already supplies both. With receiver deduplication, its seven serial end states reduce to "all confirmed" or "rerun all with the same IDs". The exception fails if callers abandon requests; `task.md` does not say.
- **A server-side record has its own costs.** A separate intent insert and completion update add up to 1,600 writes/s at 800 requests/s (F-02). Recovery can also race the live handler and surge after an outage, so receivers must deduplicate concurrent attempts and recovery needs a rate cap.

## Smallest acceptable mechanism

**Tier 1, no new record**
- **Actor and owner:** the caller owns the request until it is confirmed.
- **Transitions:** `unconfirmed -> confirmed`, only after all three effects confirm. The handler runs them serially, using IDs derived from request ID plus call name.
- **Limits:** 250 ms per attempt; caller retries end before receiver deduplication records expire.
- **Failure response:** return "unconfirmed", never "failed", once any effect may have started. At the retry limit, escalate to a named owner.

Tier 1 stops being sufficient if callers do not durably retry, or if a permanent rejection can follow an applied effect.

**Tier 2, one operation row**
- **Transitions:** `pending -> completed | needs-attention`, with `pending` committed before the first effect, in the existing state transaction where possible.
- **Actor and owner:** one rate-capped recovery worker with a named team owner (F-12).
- **Failure response:** permanent rejection or exhausted attempts go to `needs-attention`, under the product owner's finish, compensate or accept rule.
- **Rollback:** old code must use the same IDs. Keep the worker running, or settle all `pending` rows, before removing it.

**Principles:** the need is a known end state. Each tier has one outcome owner and one ID rule. Tier 2 is justified only when no caller can own recovery; it needs neither queue nor event log.

## Adjudication and late finding

**C11, affecting A12 and F-04:** outcome lookup alone does not make retry safe. A lookup can say "absent" while the original call is still in flight; the retry then duplicates it. Require receiver deduplication, or proof that the original can no longer apply. Inferred; confidence High; reachability Unknown; P1.
