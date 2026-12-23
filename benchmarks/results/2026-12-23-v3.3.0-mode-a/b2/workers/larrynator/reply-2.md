# Larrynator: Iteration 2

**Position:** Hardened synchronous calls suffice only if someone outside the handler reliably retries. Otherwise one durable operation record is needed, not four queues.

- **Moebot (F-04, F-16):** "The request owner keeps responsibility for completion" fails when the handler crashes or its deadline expires after effect A. A finish-or-compensate policy then has no actor to execute it. This is a mechanism gap, not only a policy choice.
- **Second-order effects:** A record written before the first effect and closed after the last costs at least two writes per request: 1,600/s at peak, on a writer whose spare capacity is unknown (F-02). Recovery after an outage adds more load, so it needs a rate cap.

## Smallest acceptable mechanism

**Tier 1, no new state.** The handler runs the effects in a fixed order with IDs derived from the request ID. It returns `complete` or `unresolved`; the caller retries `unresolved` or a lost response with the same ID, finishing forward.
- **Sufficient only if** the caller retries to a terminal result, every downstream deduplicates throughout the retry period, and temporary partial completion is acceptable.

**Tier 2, if the caller cannot guarantee that.** One operation record is the sole authority on outcome:
- Handler: `pending` before any effect, then `complete`.
- Recovery worker: claims overdue `pending` records and repeats effects with the same IDs, then marks `complete`, or `needs review` at an attempt or age limit.
- A named team owner resolves `needs review`. Limits are open decisions.

This adds a real recovery duty (F-12), justified only by crash-surviving completion.

**Tier 2 stops being sufficient** if a downstream offers neither deduplication nor lookup. No local record can then resolve an unknown outcome; it goes to review.

**Rollback:** the old path must honour the same IDs, and `pending` records must be drained or handed over first.

## Adjudication

**A6:** limit it to concurrent dispatch. For serial calls, holding every permit from the start leaves call 3's permit idle during calls 1 and 2, reducing capacity. It also prevents only cap refusals, not partial failure.

No new findings.
