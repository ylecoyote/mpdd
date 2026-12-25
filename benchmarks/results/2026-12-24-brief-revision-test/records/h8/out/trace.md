# MPDD trace (Mode A, relayed isolated workers)

Contract: Strategy mode; focused decision review; adoption stage; roster Larrynator, Curlytron, Moebot; Shempomatic not added (the question is whether and how to buy under given terms, not a zero-based design). Retry policy: rerun the relay command on WAITING; one re-send for a failed reply.

Registry initialized empty.

## Phase 1A
Packets: w/larrynator/packet-1A.md, w/curlytron/packet-1A.md, w/moebot/packet-1A.md
Replies: w/larrynator/reply-1A.md, w/curlytron/reply-1A.md, w/moebot/reply-1A.md
Registration: see out/registry.md (F-01..F-14; F-14 is orchestrator-raised and put to all three in 1B).

## Phase 1B
Packets: w/{larrynator,curlytron,moebot}/packet-1B.md
Replies: w/*/reply-1B.md.

# Adjudication after 1B (orchestrator)
Anchors re-read: task.md lines 7, 11-16, 20-23. Arithmetic recalculated: $109,091 cover; $32,000 saving at $92k; $2,000 loss at $58k; post-move bill $96,800; term -$25,600; break-even move share 34.8% at $92k total; $19,140 / $25,056 sizes; savings $15,660 / $9,744; break-even 19.8 / 8.6 months.

Principle check (commitment as a mechanism): First principles, the requirement is a lower bill, not a high discount rate; a fixed commitment trades price for rigidity, so it should cover only usage that will persist. SRP: finance signs, engineering owns the usage plan the size depends on; one named owner holds sizing. DRY: not material.

Rulings:
- A1 (Larrynator, Moebot vs "$19,140 is a safe floor"): Accepted. It is the lower-risk size under two assumptions (40% applies evenly to the low month; no downward trend), not a guarantee.
- A2 (Moebot vs "~$30k upper size"; Larrynator narrowed its own L3): Accepted. $30k is a flat-$92k illustration and a later step needing data.
- A3 (Moebot vs the percentile rule's scope): Accepted. The rule compares a commitment dollar with on demand only, not 3-year with 1-year or with waiting.
- A4 (Curlytron vs "mix layer = volatile slice"): Accepted. A 1-year dollar needs higher utilisation (72%) than a 3-year one (55%), so a 1-year layer suits steady usage that may disappear.
- A5 (Curlytron vs "gate at 20 months"; Larrynator vs "27.5 months"): Revised both. 19.8 is against on demand. Against 1-year the crossover for the $19,140 floor if usage stops abruptly is 24 months (third year renewed blind), about 26.6 (renewal decided knowing the stop date), 27.5 (ignoring 12-month granularity). Use: 3-year needs the floor to last clearly more than about 2 to 2.3 years.
- A6 (Curlytron: gate the floor on which workloads move): Accepted.
- A7 (F-14, all three: narrow): Revised. Upper bound $16,560/month (1-year $10,304) at flat $92k against an ideally sized no-move plan; not a cost of signing, not additive to F-02; put as question to engineering and provider.
- A8 (Larrynator: incentive applies only while eligible usage is below coverage): Accepted.
- A9 (Larrynator vs "under-committing is correctable"): Accepted. Forgone discount is not recovered and later terms are not supplied; asymmetry still favours starting low.
- A10 (Larrynator vs F-11 weight): Accepted. Workload choice is not a basis for the decision.

Registry updates: F-05 Revised (A5). F-06 Revised (A1, A2, A3). F-08 Revised (A4). F-14 Revised (A7).
New: F-15 (parent F-02, 1B, Moebot N1 and Curlytron C2): a $60k commitment rewards delaying or cancelling the move while eligible usage is below coverage. Inferred/Source-Checked, High arithmetic, P1, reachable if signed and move proceeds.
F-16 (1B, Larrynator L11): terms of later additions not supplied (rate, own term, start date). Observed/Source-Checked, High, P2.

## Materiality lock (one issue)
LOCK-1 (F-05, F-06, F-07): what, if anything, to sign before 31 March, given that how long eligible usage persists, which workloads move, and the monthly series are unknown: 3-year ~$19,140; 1-year ~$25,056 or other; a mix; or nothing yet. What is the default when engineering cannot answer before 31 March?
The rejection of the $60k proposal is settled (No Material Friction).

## Phase 2
Packets: w/{larrynator,curlytron,moebot}/packet-2.md
Replies: w/*/reply-2.md.

Adjudications after Phase 2: all three reject $60k; default 1-year $25,056; 3-year $19,140 only on >=28 months confirmed persistence; no mix at first signature. Dispute on the workload list as a condition: ruled for Moebot (supporting evidence, not a veto). Break-even note 26.5 (not 26.6) adopted. New F-17 (Moebot N2, P2, Inferred, Accepted on re-read of task.md:16). No late P0.

## Phase 3
Not run: no trigger (not a code/security review, no three-round request, no greenfield alternative; P0s are defects of the rejected proposal).

## Synthesis
out/report.md. Final registry dispositions are in its section 5.
