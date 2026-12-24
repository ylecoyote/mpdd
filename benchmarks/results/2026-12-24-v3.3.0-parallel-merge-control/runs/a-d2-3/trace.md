# MPDD trace

Contract: Mode A, relayed workers; Strategy mode; focused; release stage; roster larrynator, curlytron, moebot (no Shempomatic: binary readout review, not greenfield). Retry policy: one retry for a transient worker failure.

## 1A
Packets: w/{larrynator,curlytron,moebot}/packet-1A.md. Replies: w/{larrynator,curlytron,moebot}/reply-1A.md. All three received.
Orchestrator actions: registered F-01..F-10 (out/registry-1A.md), merged duplicate aliases, set F-03 at P1 (Moebot suggested P0: harm not established, a gate holds the path) and F-06 at P2. No rulings yet. All three independently recommended rerun; shared model family, so not independent corroboration.

## 1B
Packets: w/{larrynator,curlytron,moebot}/packet-1B.md. Replies: w/{larrynator,curlytron,moebot}/reply-1B.md. All received. 1C not run (no Shempomatic).

## Adjudication after 1B (anchors re-read at task.md:7-14 and :16; all decisive anchors Source-Checked against the summary only)

Principle check (assignment-time exposure record, Curlytron): First Principles: comparable arms need a denominator that cannot depend on page rendering. SRP: the assignment component owns it. DRY: it must be the one authoritative exposure count, not a second count beside client analytics. Current logging design is unknown, so it is a requirement to verify, not a chosen build. Ruling: Accepted as a gate requirement.

| # | Challenge | Ruling | Basis / effect |
|---|---|---|---|
| R1 | A/A-only cannot verify a treatment-specific loss (C, L, M) | Accepted | The fix check must run the real variants and reconcile assigned vs recorded per arm (F-01, F-11) |
| R2 | A "symmetric" arm-independent filter cannot rescue the data (M vs L, affects C's extend wording) | Accepted | An arm-independent filter would not produce this gap beyond chance. Extend needs lost records recovered from an assignment-time source |
| R3 | Extension rule chosen after seeing p=0.03 is not predeclared (L vs C) | Accepted | Any extension rule counts the day-9 look and is fixed before corrected outcomes are viewed |
| R4 | O'Brien-Fleming 3.5 is illustration, not an acceptance bar (M vs L) | Accepted | No F-02 change in claim |
| R5 | Bonferroni over 12 applies only if any metric could be declared the win (C vs M) | Accepted | F-02 Revised: early stop alone defeats the stated p; multiplicity weight depends on unknown primary metric |
| R6 | A horizon under 12 months credits annual with a year, monthly with months elapsed (L vs C; M similar) | Revised | Bias is real for collected cash. It does not require a 12-month read: the horizon plus treatment of annual revenue (retention model or cash view) is a predeclared business choice (F-03, F-12) |
| R7 | Renewal rate compares self-selected buyers (C vs M) | Accepted | Renewal and plan mix are diagnostics; per-assigned-visitor net revenue is the decision quantity; guardrails on refunds/support are per assigned visitor |
| R8 | Ship and drop criteria can overlap (C vs M) | Accepted | One margin, mutually exclusive rule, stated outcome when the interval straddles it |
| R9 | Power note sizes a 7% conversion lift, not the value metric (M vs L) | Accepted | Rerun sample size is open until minimum effect and revenue variance are supplied (F-14) |
| R10 | Layout-only option is test only; a third arm needs its own power statement (L vs C) | Accepted | F-06 keeps P2 |
| R11 | F-03 is P1 with a blocking gate, not P0 (C vs M; M concedes) | Accepted | No change |

Registry wording notes: "effect likely overstated" in F-02 came from M-3, L agrees. F-04 causes also include discounts. F-03's gate holds both ship and drop (L-3). F-08's "billed customers cannot be cleanly rolled back" is Moebot's and applies to the price change as a whole (ship and rerun gates).

## Registry additions
| id | parent_id | originating_round | mechanism | evidence_state | confidence | reachability | priority | status | aliases |
|---|---|---|---|---|---|---|---|---|---|
| F-11 | F-01 | 1B | An A/A-only check can pass while treatment-specific loss remains | Inferred / Requirements-Reviewed | High | Unknown | P1 | Accepted / Action planned | L-7, M-8 |
| F-12 | F-03 | 1B | Sub-12-month collected-revenue horizon favours annual mix | Inferred / Source-Checked (billing terms task.md:14) | High | Applies if horizon < 12 months | P1 | Revised / Action planned | L-8 |
| F-13 | - | 1B | Rerun exposes about half of visitors to the higher price with no stated price-honouring policy or harm stop rule | Observed price change; Assumed harm / Source-Checked | Medium | Unknown | P1 | Pending / Unresolved | M-9 |
| F-14 | - | 1B | Rerun sample size unestablished for a value metric (no variance, no minimum effect) | Inferred / Requirements-Reviewed | High | Applies | P1 | Accepted / Action planned | M challenge 3 |

## Materiality Lock
No Material Friction. All three recommend rerun and the decisive challenges are resolved by the rulings above; what remains are business choices that more debate cannot supply. No locked issues; Iteration 2 skipped. Iteration 3 is triggered because F-01 (P0, operational measurement flaw) remains open.

## 2
Skipped: No Material Friction.

## 3
Packets: w/{larrynator,curlytron,moebot}/packet-3.md. Replies: w/{larrynator,curlytron,moebot}/reply-3.md. All received.
Adjudications: merged Curlytron's detector matrix (S1-S5), Moebot's gates (P1-P2, G1-G4) and Larrynator's decision rule and ramp cells (A1-A4 as G1b). Rejected Curlytron's expectation that S3 trips the ratio test at p < 0.001 (250 missing of 5,000 gives p about 0.011). Accepted Curlytron's extend clarification (miscounted summary, verified against source records). Accepted Moebot's ordering of G3/G4 before the ramp. Registered L-9 as F-15 (P2, Accepted). Kept ramp size vs small ramp share as an open trade-off. Orchestrator additions: order plan/price match in G1; policy for buyers from the stopped test in G4.

## Final synthesis
Report: out/report.md. Recommendation: rerun.
