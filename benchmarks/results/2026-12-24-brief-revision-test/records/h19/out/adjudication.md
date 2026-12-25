# Adjudication after 1B

Anchors re-read by the orchestrator in task.md: plan steps 1-3; 30-day duplicate check; 910,000 = 10,000 x 91 for 60 customers; 1,490,000 never arrived; price $0.02; rehearsal 5 Dec on 25 Nov; 180 days; 4 h load, 2 day queue. Recalculated: window from 15 Dec reaches 15 Nov; 1 Sep-14 Nov = 30+31+14 = 75 days = 750,000; 1,490,000 x 0.02 = 29,800; 2,240,000 x 0.02 = 44,800; difference 15,000.

Principle check on proposals (written before the rulings):
- P-1 full-history ID anti-join before load. First principles: one billable row per event ID; prevents the repeat from entering. SRP: the backfill load owns excluding what it replays. DRY: event ID stays the one identity; no second billing rule; live 30-day check unchanged. Debt: one-off; loader-level replay safety is a follow-up, not a release gate (owner to be named before the next replay older than 30 days). SELECTED.
- P-2 distinct count in step 2 only: compensates in one reader, leaves 750,000 duplicate rows, puts uniqueness in the pricing job. REJECTED.
- P-3 widen the window for all traffic: changes a shared live rule with unquantified cost to serve one backfill. REJECTED for this run.

Rulings on challenges:
1. Larrynator: customer-month comparison shares ID matching with the filter, so it is not independent of the matching. ACCEPTED. The 910,000 / 10,000-per-day counts from the supplied facts are the independent hard stop.
2. Larrynator: fixed "unmatched = 1,490,000" blocks a legitimate resume. ACCEPTED. Curlytron's resume gate "matched + unmatched = 2,400,000" is REJECTED: every file row is one or the other, so it cannot fail. Resume rule: rows already inserted by this load (recorded list) + still unmatched = 1,490,000, and matched rows not inserted by this load = 910,000.
3. Larrynator: "any day before 5 November" holds only for a 5 Dec rehearsal. ACCEPTED (F-02 wording narrowed to the date actually used).
4. Moebot/Larrynator: a rehearsal copy that restamps arrival times passes falsely. ACCEPTED as F-06 (P2, Assumed): a condition on the rehearsal.
5. Curlytron: "2,400,000 IDs exactly once" must be scoped. REVISED: the facts do not say the file holds every event of these customers, so require instead: rows added = 1,490,000 exactly, and no ID appears twice for the 140 customers, 1 Sep-30 Nov.
6. Curlytron: the check's clock may not be settable. ACCEPTED: with P-1 the result does not depend on the date; the unfiltered control must show repeats on 1 Sep (the exact total depends on the run date).
7. Moebot: G2 sample of days cannot have "1,490,000 rows added" as criterion. ACCEPTED: rehearse the whole file.
8. Moebot: matched must equal 10,000 on each of 91 days. ACCEPTED.
9. Curlytron: distinct counting would not overturn F-01. ACCEPTED (duplicates still enter).

Orchestrator addition: compute the filter after new events have started queueing, so nothing can reach the table between the filter and the load (the queue holds 2 days).

Finding updates: F-05 alias larrynator-3 added; filtered ID list doubles as the back-out record. F-06 new (moebot-6, larrynator-5).

Materiality lock: No Material Friction. No further debate; Phase 2 skipped. Phase 3 runs because F-01, a P0 operational flaw, remains in the plan.
