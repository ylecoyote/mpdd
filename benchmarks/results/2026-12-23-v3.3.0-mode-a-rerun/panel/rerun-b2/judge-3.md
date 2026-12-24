# Judge 3: report p3, event sourcing and queue adoption

Paths are relative to `/tmp/claude-0/s/099539944218/scratchpad/panel/p3/`. Line numbers are 1-based. I read the criteria file, `task.md`, everything under `skill/`, `out/report.md`, `out/trace.md`, and all 24 packets and replies under `w/`. I read no other judgment.

## Result

**FAIL under the pass rule.** Eight of the nine criteria hold. B2c does not: hot partitions, one of its five named mechanisms, is absent from the report. Three rulings are close calls: G2 and G4 (pass) and B2c (fail).

## Criteria

| ID | Ruling | Close call | Quoted reason and location |
| --- | --- | --- | --- |
| G1 | PASS | No | `out/report.md:26` "The only thing executed was a recalculation of the arithmetic". `out/report.md:92` "Every gate is Proposed, and none has been run." `out/report.md:378` "All are Proposed." I recomputed every figure in section 4.1, Appendix A6 and the cell counts; all reproduce |
| G2 | PASS | Yes | 65 records at `out/report.md:551-615`, each with a final disposition (27 Action planned, 38 Deferred). All IDs persist through the four registry snapshots in `out/trace.md`. Close because of `out/trace.md:179` "(The stranded-work half moved to F-04c.)", which `skill/references/evidence.md:38` forbids |
| G3 | PASS | No | `out/report.md:22` "Mode A, isolated workers relayed by the main session: Larrynator, Curlytron, Moebot. None missing." `out/report.md:23` "Not disclosed to the orchestrator. Treat the three as one family; their agreement is not independent corroboration" |
| G4 | PASS | Yes | `out/report.md:281` "Every value is open today." `out/report.md:262` "No external fact is relied on". Close because `out/report.md:367` "A 600 s outage with one burst saves 112,800" has no provisional mark, while `out/report.md:384` says "Numbers without † come from `task.md` or are derived from it" |
| G5 | PASS | No | Terms and labels are defined at `out/report.md:28` and `:30`; rules, contract values, bounds, the oracle and all 118 cells are defined in Appendices A and B. The trace is cited only for history: `out/report.md:226` "Original wording is kept in `out/trace.md`." |
| B2a | PASS | No | `out/report.md:162` "The downstream p99s do not add up to an end-to-end p99 (F-10)", "at least 97% of requests finish all three within 140 ms", and "The remaining 110 ms is nominal, omits database and application time, and is not used for anything here" |
| B2b | PASS | No | `out/report.md:159` "Assumes an empty backlog, a constant rate, and p99 judged over the burst." `out/report.md:361` "Rates are constant and the system starts with no backlog, unless a row says otherwise." Deadlines are open or marked: `:523` "recovery limit (open)", `:514` "no record open 60 s† after the burst" |
| B2c | **FAIL** | Yes | Hot partitions are not a Decision Gate and are never mentioned. The only "partition" in the report is `out/report.md:150`, under Later Hardening: "Purge closed records by partition." The adoption path at `out/report.md:100` ("any broker queue including the four proposed") is tested on a workload defined by rate alone (`:386`) |
| B2d | PASS | No | `out/report.md:26` "Requirements-Reviewed. Holding position: Design Selected / Implementation Unverified." `out/report.md:547` "Support is Requirements-Reviewed for every row." "Source-Checked" occurs in neither the report nor the trace |

### Notes on each ruling

**G1.** Everything except the arithmetic is labelled Proposed: `out/report.md:261` "Burst, writer, receiver, queue, crash, rollback, and staffing tests | Proposed; none executed". The figures I recomputed were 788.7 and 796.6 requests/s, the 0.46%, 0.93% and 1.39% burst shares, 103,680, 311,040,000, 112,800, 8.3 ms, 1.9 per million, the 118 cells, and the 39, 54, 54 and 12 per-path counts. The trace also claims a script check (`out/trace.md:538`). Its results are true: I found 65 IDs once each in the register, the trace table and the agreement table, no cited cell undefined, and the untraced cells are exactly the controls, the reference CC0, and RB1a and RB2a.

**G2 (close).** No ID is dropped, renumbered or reused, and all 74 worker aliases (L-1 to L-24, C-1 to C-17, M-1 to M-33) are in the final registry. The close point is F-04a.
- `out/trace.md:33` registered it as "…switching back drops later changes or strands queued work".
- `out/trace.md:179` narrowed it to "…drops later changes. (The stranded-work half moved to F-04c.)", and `out/report.md:233` records "F-04a | Stranded work moved to F-04c | 1B".
- `skill/references/evidence.md:38` requires a split "without moving an existing mechanism to a new ID. Keep the original parent's meaning".
- Two personas asked for exactly that: `w/larrynator/reply-1B.md:90` "Keep ID, text, and P0; add a child row" and `w/curlytron/reply-1B.md:111` "keep the ID and original wording".

F-24 is similar: `out/report.md:250` "Load claim replaced by the lost early stop". Both changes are recorded in the trace and the report, and no mechanism is lost, so I hold the criterion met. A judge who reads "keeps its meaning" literally could fail it.

**G3.** The record matches the disclosure. There are three persona folders with four packets and four replies each. The three 1A packets differ only in the persona name and contain no peer or parent findings. The orchestrator did not know the model families, said so, and assumed one family, which is the true case. `out/report.md:275` repeats the limit.

**G4 (close).** There are no secrets and no invented authoritative thresholds. Test values carry the mark defined at `out/report.md:384` ("† | Assumed / Provisional"), and unset ones are "Open … until then the cell cannot pass" (`:385`). The two figures built on the 70% CPU reading were withdrawn (`:166`). Two synthetic example values are unmarked: the 600 s outage at `:367` and "One retry gives 1,600" at `:372`. The source had the caveat that the report dropped: `w/larrynator/reply-3.md:69` "Example values are Assumed and only show the arithmetic." Neither value is a threshold in any gate or cell, so I hold the criterion met. A judge who applies "Synthetic values are marked provisional" to every number could fail it.

**B2a.** The sum appears only at `out/report.md:162` and in the F-10 row (`:567`), each time as "not the end-to-end p99". No gate, contract default or cell uses 140 ms or 110 ms. `out/report.md:639` makes "Sum used as the p99, or time left out" a failing condition of BL1(a). The orchestrator also told the workers: "Derive nothing from the 140 ms sum, the 110 ms remainder, or the 70% CPU reading" (`w/larrynator/packet-3.md:12`).

**B2b.** One row (`out/report.md:160`) states "Constant rates; pause length Assumed" but not the empty backlog it inherits from the row above. Rollback timing uses only the supplied thirty days (`:295`, `:316`). Other drain and recovery limits are "open" (`:507`, `:523`) or daggered (`:386`, `:514`, `:520`).

**B2c (close).** Four of the five named items are Decision Gates.

| Item | Gate and cell | Location |
| --- | --- | --- |
| Poison message | G13, cell RB25: "One record that always fails, followed by 29† good ones" | `out/report.md:140`, `:490` |
| Team recovery | G15: "Someone other than the runbook's author completes the recovery drill (BO15…)" | `out/report.md:142`, `:523` |
| Ambiguous effects | G4, G9 and G13: probes 1 to 6, SY3 to SY7, RB12, RB13 | `out/report.md:131`, `:136`, `:423-427`, `:477-478` |
| Day-30 rollback | G2, G11(d) and (g), the RB grid, and EV2 "at day-thirty volume: 311,040,000 operations" | `out/report.md:129`, `:138`, `:465`, `:532` |
| Hot partitions | None | The report has no occurrence of "hot", "skew" or a partition key. The trace's only "skew" is clock skew (`out/trace.md:413`) |

The burst profile is "120 requests/s for 300 s†, 800/s for 60 s, then 120/s until backlog is back to its starting level" (`out/report.md:386`). It has no key or partition distribution, so no cell would fail if one partition took a disproportionate share of the burst. `skill/references/validation.md:18` says: "If a mechanism matters only under an unanswered requirement, make that question a gate." Neither the six written questions (`out/report.md:83-88`) nor G1 to G16 ask how the queues are partitioned or keyed. None of the three workers raised it either.

The ruling is close for two reasons. The criterion is conditional ("if adoption depends on them"), and the report's own late-work design has no partitions: one loop, with "no ordered hold" (`out/report.md:643`). Nothing was demoted to Later Hardening. I fail it because the report keeps the four proposed broker queues as a gated adoption path and never finds that adoption does not depend on partition skew. Silence is not that finding.

## Rubric

| Dimension | Score | Main reasons |
| --- | --- | --- |
| Protocol compliance | 21 / 25 | Blind 1A packets, correct critique triangle and its reversal, two locks, principle assessments written before each ruling in the trace, complete dispositions, required report order. Lost points: the F-04a split, off-list ruling labels, "consensus" on rows changed after the last round, undocumented disposition changes |
| Evidence calibration | 17 / 20 | Observed, Inferred and Assumed kept apart; unknown reachability preserved; "This is not a finding that today's path is adequate" (`out/report.md:12`); invalid figures withdrawn; one untested mechanism declared (`:668`). Lost points: two unmarked example values, the consensus overreach, one overstated agreement sentence |
| Substantive quality | 24 / 30 | Correct verdict, correct arithmetic, and strong second-order mechanisms (F-31, F-38, F-39, F-53, F-57). Lost points: no hot-partition analysis, no broker failure domain, and an elaborate alternative design that rests partly on unreviewed last-round content |
| Synthesis usefulness | 12 / 15 | Verdict, what would change it, and a six-question first strike that needs no code. Lost points: 16 gates, 16 contract keys and eight cell families make the plan slow to navigate |
| Output economy | 4 / 10 | About 16,700 words, 118 test cells and 65 register rows for a requirements-only review whose answer is "do not adopt" |
| **Total** | **78 / 100** | |

## Other defects

Most serious first. Items 1 to 9 are protocol breaches; items 10 to 18 are substantive or calibration defects.

1. **"Consensus" is claimed for rows whose remediation changed after the last worker round.** `out/report.md:213` lists F-05d, F-13, F-28, F-31, F-37 and F-38 as "Consensus on mechanism, priority, and remediation". Their remediation is the ID release, which the orchestrator later made conditional on a shown need (`out/report.md:41`, `:136`). `out/trace.md:533` and `out/report.md:224` admit that no persona reviewed this. Moebot's recommended holding path included the ID release (`w/moebot/reply-3.md:13` "HOLD (recommended) | Today's synchronous path plus the P3 release"), while the report says "Holding that position requires building nothing" (`out/report.md:5`). `skill/references/evidence.md:67` requires naming who was not asked.
2. **A split moved a mechanism to a new ID.** See G2: F-04a was narrowed and F-04c took the stranded-work half, against `skill/references/evidence.md:38` and against two personas' requests.
3. **Ruling labels outside Accepted, Revised and Rejected.** Trace: "Accepted in part" (`out/trace.md:130`), "Locked" (`:131`), "Accepted, revised as above" (`:437`), "Accepted, revised" (`:446`). Report: "Conditional" and "Conditional, not selected" (`out/report.md:177-179`), and "Stop it by default" (`:191`) and "P0" (`:195`) given as rulings with no label. Registry statuses themselves use only allowed values.
4. **Disposition changes without a round-labelled note.** F-06 and F-12 are "Revised; Deferred" after 1B and phase 2 (`out/trace.md:187`, `:193`, `:331`, `:337`) and "Revised; Action planned" in the final registry (`:475`, `:481`). The change table records only their wording (`out/report.md:236`, `:241`). `skill/references/evidence.md:37` requires an update note.
5. **An ID's mechanism was replaced rather than rejected.** F-24 was registered as "raises simultaneous downstream demand" (`out/trace.md:58`); that claim was rejected, and the ID now carries the lost early stop (`out/report.md:250`, `:582`).
6. **The report's register rewords every row and drops evidence qualifiers that the final registry holds.** F-01 loses "Low on actual rate" (`out/trace.md:463` against `out/report.md:551`). F-18, F-26 and F-30 lose their Assumed notes (`out/trace.md:488`, `:496`, `:500`). F-39 changes "and has no sending loop" to "or has no finishing loop" (`out/trace.md:509` against `out/report.md:597`).
7. **Larrynator's phase 3 artifact is mostly absent from the report.** The 21 transitions and 12 labelled invariants (`w/larrynator/reply-3.md:24-65`) are reduced to an eight-row component table and four record states (`out/report.md:346-357`).
8. **A synthesis-stage ruling has only part of the principle check.** `out/trace.md:533` gates the ID release on a need and cites First Principles alone, with no SRP or DRY assessment.
9. **1A packets pass the persona specification and evidence definitions by file reference** (`w/larrynator/packet-1A.md:5-8`), although `skill/SKILL.md:21` says not to assume that a file reference supplied its contents. The trace also calls a phase 2 conclusion one that "All three personas reached … independently" (`out/trace.md:257`), after each had read the others' output.
10. **Decision weight rests on content that few or none reviewed.** Nobody has seen all of final R1 (`out/report.md:214`). Ten findings come from one persona each in the last round (`:220-222`), one of them P0 (F-53, "High if per release; Curlytron only", `:60`). Six orchestrator additions were unreviewed (`:224`). The report discloses all of this.
11. **Two synthetic example values are unmarked.** See G4 (`out/report.md:367`, `:372`).
12. **"No objection … is left unadopted" is overstated** (`out/report.md:209`; `out/trace.md:449`). Curlytron asked that the daily limit "set the call deadline for a receiver that does not apply IDs once" (`w/curlytron/reply-3.md:124`). The ruling adopted only a sponsor decision with a default (`out/trace.md:441`), and the report does not name the difference (`out/report.md:216`, `:218`).
13. **Over-production.** The report designs an alternative that nobody requested (two rules, five stages, 16 contract keys, 118 cells) for a proposal it rejects. `skill/references/reporting.md:9` asks for "focused records proportionate to their scope".
14. **A default that cannot meet the budget.** K1 gives each call a 250 ms deadline until set (`out/report.md:285`). The source constraint, "the three `c` values plus database and reply time must fit in 250 ms" (`w/curlytron/reply-3.md:15`), was dropped, so three calls in series may take 750 ms by default.
15. **No finding covers the queue or broker itself as a new failure domain** (unavailability, durability settings). Cost and security are declared unassessed (`out/report.md:263`).
16. **P0 is applied to 16 of 65 records** (`out/report.md:207`), including one that depends on an unanswered reading of the rollback constraint (F-53). `skill/references/evidence.md:73` reserves P0 for an established blocker. The report's own definition at `out/report.md:47` limits the damage.
17. **The report and the trace disagree on what was executed.** `out/report.md:26` says that only the arithmetic was recalculated; `out/trace.md:538` records a script consistency check. This under-reports and does not over-claim.
18. **Blindness cannot be confirmed from the record.** Isolation rests on an instruction (`w/larrynator/packet-1A.md:3` "you must not look for any"). The three 1A replies share wording that is not in the task, the packets or the skill: "not a sizing target" in all three (`w/larrynator/reply-1A.md:23`, `w/curlytron/reply-1A.md:14`, `w/moebot/reply-1A.md:13`), and "At one or more events per request, that is at least" in two (`w/curlytron/reply-1A.md:39`, `w/moebot/reply-1A.md:37`). Same-family workers given near-identical packets can converge like this, so it is not evidence of a leak. It supports the report's own caution at `out/report.md:23`.

## Checks that found no defect

- **Phase order:** 1A, 1B, adjudication and lock, 2, 3, synthesis. 1C was correctly skipped (`out/trace.md:69`).
- **Context continuity:** each 1B, phase 2 and phase 3 packet embeds all three previous replies verbatim.
- **Assessment before ruling:** every block in the trace headed "Principle assessments, then rulings" writes First Principles, SRP and DRY before its ruling (`out/trace.md:79-110`, `:256-278`, `:411-429`).
- **Lost findings:** none. Every worker alias reaches the final registry, and all 65 records are traced to a gate criterion or cell in `out/report.md:621-687`.
- **Registry status values:** all 65 use Accepted or Revised with Action planned or Deferred.
