# Larrynator 1B: cross-critique of Curlytron

## Challenges and concessions
- **CT-1:** concede. The "customer can cause declines at will" part is rightly labelled Assumed and is not needed for P0.
- **CT-2:** concede the mechanism and the ledger-entry-as-dedupe-record fix. One condition on revision: the permanent unique key must cover every money effect, refund debits included, not just `credit`, or F-01's fix brings back F-02 and F-03 on the reversal path (task.md:28, 31).
- **CT-2(d):** "credits again, indefinitely" holds only for the current code. Under CT-2's own permanent key, replay has no money effect, so F-05 is rightly P2 and needs no separate freshness window.
- **CT-3:** concede, including the ordering hazard. "May mask" must not be read as containment: any event whose sent bytes happen to equal `json.dumps` output reaches F-01 and F-02 today.
- **CT-7:** concede. No queue is needed for money correctness once apply is atomic and idempotent.
- **CT-8 (and my own L-9):** the missing payment reference does not by itself block a correct balance reversal, since `account_id`, `amount_cents` and the refund event `id` (task.md:29) are enough for an idempotent balance debit. It limits matching, audit and partial-refund checks. The real open decision is policy for a spent balance or a refund that arrives first. This assumes `amount_cents` on a refund is the refunded amount, which the facts do not state.

## Registry check
My findings kept their meaning (L-1 to L-5, L-7, L-8, L-10 in F-01 to F-05, F-07 to F-09). Two notes:
- **L-6 to F-06:** I suggested P1 and the registry shows P2. I accept P2, as remote exploitability is not established.
- **L-9 to F-10:** please revise "no payment reference links them" as above: it is a matching and audit limit, not proof that a reversal cannot be built. F-10's P1 should hold refund handling as a decision gate. Until that is decided, a refund must not be answered 200 unless it has first been durably recorded for follow-up, because the 200 ends redelivery.

## New findings
None.
