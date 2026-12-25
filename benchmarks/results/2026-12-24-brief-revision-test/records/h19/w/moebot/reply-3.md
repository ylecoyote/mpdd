# Moebot, Iteration 3 (delta only, all Proposed and unexecuted)

- **Invoice run must be safe to retry.** The plan does not say that step 3, or a rerun of step 2, knows which adjustments were already sent. If "amount already invoiced" omits them, a rerun after a partial send bills twice (Assumed).
- **The queue needs a stop rule.** The 44 h margin covers the planned 4 h load only. A filter run, a stall or a resume all spend it.
- **On the addition:** I agree with filtering after queueing starts, with one caveat: the facts say events queue "during the load", not that queueing can be started earlier, so confirm that before relying on it.

## Gates

**G-Issue**
- Decision: release of step 3.
- Claim: each customer gets the adjustment once.
- Method: on a copy, or by dry run with no external send, stop the invoice run partway and rerun it; also rerun step 2 after adjustments are recorded.
- Pass: across both runs, exactly one invoice per customer with a non-zero difference; the second step 2 run shows $0 owed for those already invoiced; sent total equals the approved $29,800.
- On failure: do not send; freeze the approved amounts and track sent status per customer.

**G-Queue**
- Decision: start and continuation of step 1.
- Claim: no new event is lost while the backfill holds the queue.
- Method: before starting, set an abort time measured from the start of queueing (provisional 24 h, half of the 48 h capacity; assumes normal arrival rate) and name who calls it; after the load, compare events queued with events taken from the queue.
- Pass: the queue is drained before the abort time, with every queued event either loaded or explicitly dropped by the duplicate check.
- On failure: stop the backfill, let the queue drain, resume later with the recomputed filter.

No disagreement with the rulings.
