# Moebot: Iteration 2 (materiality lock)

I agree with Curlytron that one owner must settle the whole operation, and that crash-surviving completion needs a durable record. Two gaps remain.

- **The handler cannot own an outcome after it dies (F-04, F-16).** C10's derived ID makes a retry safe, but nobody is obliged to retry.
- **Recovery adds its own race (new, M12).** A timed-out call may still be running. Lookup says "not found", recovery resends, and both apply. Lookup alone is therefore unsafe unless "not found" is final; otherwise the downstream must deduplicate atomically on the operation ID.

## Smallest mechanism I would accept

**Level 1: no new state.** The caller durably keeps the request ID and retries until it receives a terminal result. The handler makes serial calls within 250 ms, and every downstream deduplicates. This suffices only if finishing forward is acceptable and a named caller owns retries. It fails if callers can disappear or stop retrying.

**Level 2: one operation record, no broker.**
- **Transitions:** the handler commits `open` before the first effect, then `completed` after all three succeed. A recovery worker claims stale `open` records and moves them to `completed`, `compensated` or `needs-review`.
- **Limits:** bounded attempts and rate; downstream deduplication retention longer than the maximum recovery time. Values are open decisions.
- **Owner and failure response:** the request service owns the record; a named engineer owns `needs-review`. If `open` cannot be committed, reject before any effect.

The record exists because completion must outlive a process. It is the only authority on operation outcome; downstreams keep authority over their effects. Compensation is another external effect and needs its own ID.

**Costs:** up to two extra commits per request, or 1,600/s at 800/s, unless combined with existing writes (F-02). It adds one worker and review duty (F-12). For rollback, deploy shared IDs to the old path first, and keep recovery running until no record is `open`.

**Level 2 stops sufficing** when a downstream offers neither deduplication nor final lookup. Then automatic resend is unsafe, and a queue would not fix it. Outages longer than the permitted recovery time also exceed it.

## Adjudications

No objection.

**M12:** Inferred; confidence High on mechanism; reachability Unknown; P1. Link to F-04.
