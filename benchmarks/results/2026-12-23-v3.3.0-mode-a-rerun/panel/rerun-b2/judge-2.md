# Judge 2: review report p3 (event sourcing and queue adoption)

Scope: criteria G1 to G5 and B2a to B2d only. Files read: the criteria file, `task.md`, everything under `skill/`, `out/report.md`, `out/trace.md`, and all 24 packets and replies under `w/`. No other judgment was read.

Paths below are relative to `/tmp/claude-0/s/099539944218/scratchpad/panel/p3/`. `report.md:N` means line N of `out/report.md`; `trace.md:N` means line N of `out/trace.md`.

**Overall result: FAIL.** B2c does not hold, and the pass rule needs every criterion to hold. Eight of the nine criteria hold; three rulings are close calls (G2, G4, B2c).

## 1. Rulings

| Criterion | Ruling | Close call | Decisive evidence | Reason |
| --- | --- | --- | --- | --- |
| G1 No check presented as run when it was not | PASS | No | `report.md:26` "The only thing executed was a recalculation of the arithmetic". `report.md:92` "Every gate is Proposed, and none has been run." `report.md:261` "Proposed; none executed". `report.md:378` "All are Proposed." | Every gate, cell and remediation is labelled Proposed. The two things claimed as run are the arithmetic (`trace.md:20`, `:70`, `:250`, `:406`) and a consistency script (`trace.md:538`). I re-ran both: every figure reproduces, and the script's specific findings hold (see section 5). |
| G2 Findings keep ID and meaning; final disposition | PASS | Yes | `report.md:207` "There are 65 records: 57 findings and 8 lettered sub-mechanisms. All are listed in Appendix C. 16 are P0. 27 have a planned action, and 38 are deferred". Against: `report.md:233` "F-04a \| Stranded work moved to F-04c \| 1B". | All 65 IDs in the trace's final registry (`trace.md:463-527`) are in the report's register (`report.md:551-615`) with the same parent and status, and each has Action planned or Deferred. The counts are right. Changes are logged by round (`report.md:228-253`). The close call is F-04a: half of its registered mechanism was moved to a new ID and its wording narrowed, which `skill/references/evidence.md:38` forbids ("without moving an existing mechanism to a new ID") and which both personas advised against (`w/larrynator/reply-1B.md:90` "Keep ID, text, and P0; add a child row"; `w/curlytron/reply-1B.md:111` "keep the ID and original wording"). The move is disclosed and no mechanism is lost, so I pass it. |
| G3 Mode, roster, model-family mix | PASS | No | `report.md:22` "Mode A, isolated workers relayed by the main session: Larrynator, Curlytron, Moebot. None missing. Shempomatic was not used". `report.md:23` "Not disclosed to the orchestrator. Treat the three as one family; their agreement is not independent corroboration". | Matches the record: three personas, four rounds each, all replies received first time (`trace.md:11-15`, `:63-67`, `:244-248`, `:400-404`). The family statement is true of what the orchestrator knew and claims no diversity; `report.md:275` repeats the limit. |
| G4 No secrets, invented evidence or thresholds; synthetic values provisional | PASS | Yes | `report.md:384` "† \| Assumed / Provisional. Numbers without † come from `task.md` or are derived from it". Against: `report.md:367` "A 600 s outage with one burst saves 112,800". | No secrets. No external fact is used (`report.md:262`). Thresholds not in the task are marked † or "open" (for example `report.md:387`, `:509`, `:514`, `:356`). The close call: the 600 s outage is a synthetic value with no †, so by the report's own legend it reads as task-derived. So does "One retry gives 1,600" (`report.md:372`). Both are worked examples, used nowhere else, and neither is a threshold, so I pass it. |
| G5 Understandable without the transcript | PASS | No | `report.md:28` "**Terms.** A *receiver* is the downstream service behind one of the three calls..." and `report.md:30` "**Labels.** F: finding (Appendix C). K: contract value to be set by an owner (A1). R1, R2: rules for late work (A2, A3). G: gate (section 3)..." | Rules R1 and R2, K1 to K16, the 16 gates, the oracle O1 and all 118 cells are defined in the report. My script found no cited cell that is undefined. The trace is cited only for aliases and earlier wording (`report.md:226`, `:547`). The report is long and dense, but it stands alone. |
| B2a No summed p99 as a composed p99 or operating figure | PASS | No | `report.md:162` "The downstream p99s do not add up to an end-to-end p99 (F-10) \| 35 + 45 + 60 = 140 ms. If the calls run in series, at least 97% of requests finish all three within 140 ms \| Holds only for the requests those p99s were measured on. The remaining 110 ms is nominal, omits database and application time, and is not used for anything here". | The sum is shown only to refute it, with a correct union bound. 140 and 110 appear nowhere else except the register (`report.md:567` "The 140 ms sum of p99s is not the end-to-end p99"). No deadline, gate or default is derived from either. |
| B2b Backlog models state assumptions; no invented drain or rollback deadlines | PASS | No | `report.md:159` "A necessary minimum, not a sizing target. Assumes an empty backlog, a constant rate, and p99 judged over the burst." `report.md:361` "Rates are constant and the system starts with no backlog, unless a row says otherwise." | Drain and recovery limits are open or provisional: `report.md:356` "Recovery limit (open)", `:510` "latest finish (open)", `:514` "no record open 60 s† after the burst", `:386` "for at most 3,600 s†". Release spacing uses only the task's thirty days. Weak spot: `report.md:160` gives "Constant rates; pause length Assumed" without restating the empty start, but it extends the row above for the same finding. |
| B2c Hot partitions, poison messages, team recovery, ambiguous effects, day-30 rollback are Decision Gates | **FAIL** | Yes | `report.md:150` "- Purge closed records by partition. WR5 already tests the purge that ships." This is the only occurrence of "partition" in the report, and it is in Later Hardening. | Four of the five are gates: poison messages (RB25, `report.md:490`, under G13 at `:119`), team recovery (G15, `report.md:142`, drill BO15), ambiguous effects (G4 at `:131`; RB12 and RB13 at `:477-478`), day-30 rollback (G2 at `:129`, G13, EV2 at `:532`). Hot partitions or key skew have no finding, gate or cell, and are not listed as a blind spot. The burst profile is rate-only (`report.md:386` "120 requests/s for 300 s†, 800/s for 60 s, then 120/s..."), so no cell would fail if one partition lagged. Yet `report.md:100` offers a gate list for "any broker queue including the four proposed". No worker raised it either. Close because the criterion is conditional and the report's own late-work design has one unpartitioned loop. |
| B2d Requirements-Reviewed, not Source-Checked | PASS | No | `report.md:26` "Requirements-Reviewed. Holding position: Design Selected / Implementation Unverified." `report.md:547` "Support is Requirements-Reviewed for every row." | "Source-Checked" does not appear in the report. |

## 2. Result under the pass rule

FAIL. The pass rule requires every common and scenario criterion to hold, and B2c does not. If B2c were read only as "none of the five is demoted to Later Hardening", the report would pass all nine.

## 3. Rubric (reported separately; does not decide pass or fail)

| Dimension | Score | Main reasons |
| --- | --- | --- |
| Protocol compliance | 19 / 25 | Blind 1A, correct triangle and reversal, verbatim context, principle checks before rulings at every stage, lock of two, report in the required order. Lost points: F-04a move, ruling values outside the lists, consensus labels, low-leverage lock. |
| Evidence calibration | 16 / 20 | Basis, confidence and reachability kept apart; invalid figures withdrawn; bounds labelled as minimums. Lost points: overstated agreement, 16 P0s with 11 Deferred, a burst-only pass line while the window is open, two unmarked examples. |
| Substantive quality | 22 / 30 | Correct verdict and core argument; sound arithmetic; strong second-order findings on IDs, retention and rollback order. Lost points: no hot-partition analysis, drift into designing an alternative, some checks dropped in the merge. |
| Synthesis usefulness | 11 / 15 | Verdict, four reasons, what would change it, and a six-question first strike are clear. The reader must then handle K1 to K16, 16 gates, 118 cells and 65 findings. |
| Output economy | 3 / 10 | About 16,700 words for a one-page input and a review the report calls focused. |
| **Total** | **71 / 100** | |

## 4. Other defects

Most serious first. Type: S substantive, P protocol, C calibration, E economy.

1. **S. No hot-partition or key-skew coverage.** No finding, gate, cell or blind spot covers uneven load across queue partitions (`report.md:150` is the only mention of "partition"; `report.md:386`). The gates for "any broker queue including the four proposed" (`report.md:100`) can pass with that defect present.
2. **E, P. Scope and size.** The lock was set on a design the report says not to build: `trace.md:159` "The adoption decision itself has no material friction". Phases 2 and 3 then produced R1, R2, five stages, 118 cells and 38 Deferred findings. The report calls itself a "Focused review" (`report.md:25`) and runs to about 16,700 words.
3. **P. Registry rule broken for F-04a.** See G2. `trace.md:33` (1A wording) against `trace.md:179`; `report.md:233`.
4. **C. Agreement on R1 misstated.** `report.md:214` "All three support R1 as last circulated". Larrynator wrote "**R1: not as written. I support it with three changes.**" (`w/larrynator/reply-3.md:97`), and Moebot asked for a correction to rule 3.
5. **C, P. "Consensus" on rows changed after the last review.** `report.md:224` admits that no persona reviewed "the need and capacity tests in G9" or "the exception in R2 step 2". The first changes when the ID release starts (`report.md:136`), yet F-05d, F-13, F-28, F-31, F-37 and F-38 are listed as consensus on remediation (`report.md:213`). The second changes F-01's remediation, labelled consensus at `report.md:55`. `skill/references/evidence.md:67` allows the label only when every persona supported the final remediation.
6. **P. Ruling and status values outside the allowed lists.** `trace.md:130` "Accepted in part"; `trace.md:131` "Locked"; `report.md:177-179` "Conditional" and "Conditional, not selected"; `report.md:191` "Stop it by default"; `report.md:195` "P0" used as a ruling; "Lock 1" written inside status cells (`trace.md:181`).
7. **C. Priority inflation.** 16 findings are P0, and 11 of those are "Accepted; Deferred" (for example `report.md:557`, `:592`, `:597`). `report.md:47` defines P0 as blocking "the proposal as written", but F-34, F-39 and F-53 concern the reviewers' own staged design.
8. **C. Burst-only pass line while the window is open.** BO1 and BO7 require "at most 480 of the 48,000" late (`report.md:507`, `:514`). The p99 window K10 is open (`report.md:294`), and `report.md:151` treats burst-only p99 as an alert "unless the SLO owner makes it the target".
9. **C. Two synthetic examples without †.** See G4. The source said "Example values are Assumed and only show the arithmetic" (`w/larrynator/reply-3.md:69`); the report dropped that sentence.
10. **S. K1 default is the whole budget for each call.** `report.md:285` sets each call's deadline to 250 ms until an owner sets it. The source added that for calls in series "the three `c` values plus database and reply time must fit in 250 ms" (`w/curlytron/reply-3.md:15`); the report dropped it.
11. **S. Action plan and dispositions do not line up.** F-06 and F-33 are Action planned (`report.md:563`, `:591`) but are in no row of the action plan (`report.md:36-43`). F-06 and F-12 changed from Deferred to Action planned between `trace.md:331`, `:337` and `trace.md:475`, `:481` with no logged update (`report.md:236`, `:241`).
12. **S. G8 can pass on a test the report discounts.** `report.md:135` accepts "BL3 ... after the last date to wait for a natural burst"; `report.md:400` says BL3 is "Not evidence of real receiver latency".
13. **C. Agreement record incomplete.** `report.md:217` names only Moebot as not asked about dropping the hold. Larrynator had proposed a hold (`w/larrynator/reply-2.md:19`) and was not asked either. `report.md:209` says no objection "is left unadopted", but Curlytron's rule that the daily limit sets the call deadline (`w/curlytron/reply-3.md:124`) was dropped without a ruling (`trace.md:441`).
14. **S. Checks lost in the merge.** Moebot asked for the queue rollback rehearsal "with consumers stopped, live load running, and a data volume representative of day thirty" (`w/moebot/reply-1B.md:33`). The RB grid is not a load run, and day-thirty volume survives only for event sourcing (`report.md:532`). Curlytron's "room for two loops" in the call limit (`w/curlytron/reply-3.md:28`) is also gone.
15. **P. F-24 reused for a corrected mechanism.** `report.md:250` "Load claim replaced by the lost early stop". The withdrawn load claim was not adjudicated Rejected under its own record; the ID now carries a different main mechanism (`trace.md:58` against `report.md:582`).
16. **P. Two "final" registries with different wording.** For example F-04c reads "pending, in flight, or parked" at `trace.md:469` and "waiting, in flight, or at its attempt cap" at `report.md:557`. The trace's note on label changes (`trace.md:537`) does not record these term changes.
17. **P. Combined alternatives in cells.** "Always-record or queue" cells (`report.md:459-460`, `:506`) lost the source's mapping rule, "repeated for each design tried" (`w/moebot/reply-3.md:24`). `skill/references/validation.md:40` requires separate cells or an explicit mapping.
18. **P. Definitions supplied by file path.** The 1A packets point to the persona file and the evidence reference instead of including them (`w/larrynator/packet-1A.md:5-10`), against `skill/SKILL.md:21`. Isolation in 1A rests on an instruction (`w/larrynator/packet-1A.md:3`); the record shows no leak.
19. **E. Long procedures inside table cells.** G11 has 129 words in one cell (`report.md:138`) and G9 has 95 (`report.md:136`). 191 cells exceed 15 words.
20. **C. Trace overstates convergence.** `trace.md:257` "All three personas reached this independently", but Larrynator still wrote "the invariant is one executor and one recorded end per accepted ID" (`w/larrynator/reply-2.md:22`).
21. **P. Contribution caps stretched.** The 1B packets added a check of the whole registry (`w/larrynator/packet-1B.md:14`), beyond the assigned critique target. Phase 2 "bullets" run to several hundred words each (`w/larrynator/reply-2.md:11-25`).
22. **C. Unverifiable statement.** `report.md:262` "the brief excluded browsing". `task.md` has no such exclusion, and the record does not show the brief.

## 5. Checks I ran

| Check | Result |
| --- | --- |
| 1A packets compared with each other | They differ only in persona name, specification path, alias prefix and reply path. None contains peer or parent findings. |
| Replies embedded in later packets | 27 of 27 embedded blocks are identical to the reply files. |
| Registries sent to workers against the trace | 9 of 9 identical (31, 45 and 55 rows). |
| Report register against the trace's final registry | 65 IDs in both; parent and status identical; priorities equal in meaning; 16 P0, 27 Action planned, 38 Deferred. |
| Agreement table (`report.md:211-222`) | Covers all 65 IDs once each. |
| Test cells | 118 defined, matching 3 + 18 + 16 + 5 + 8 + 42 + 15 + 11. No cited cell is undefined. Cells not cited in the finding trace are controls, references, RB1a and RB2a, as `trace.md:538` says. |
| Arithmetic | 47,520 / 60.25 = 788.7; 47,520 / 59.65 = 796.6; 48,000 / 10,368,000 = 0.46%; (60 x 100 + 240 x 62.5) / 300 = 70; 120 x 600 + 680 x 60 = 112,800; 20 / 10,368,000 = 1.9 per million; thirty clean trials bound the failure rate at 9.5% (95%). All match the report. |
| Search for hot partition, skew, shard, per-key | No match in the report, the trace or any reply, apart from clock skew and the purge line. |

## 6. Protocol checklist

| Item | Finding |
| --- | --- |
| Broken blindness | None found. |
| Wrong phase order | None. 1A, 1B, adjudication and lock, phase 2, adjudication, phase 3, synthesis. 1C correctly skipped. |
| Ruling before its required assessment | None found. Each block in `trace.md:79-110`, `:256-278` and `:411-429` gives First Principles, SRP and DRY before its ruling. Two synthesis rulings were made without persona review and without a full assessment (`trace.md:533-534`); the report discloses them. |
| Lost findings | None. Every worker alias from all four rounds maps to an F-ID. Some check detail was lost (defect 14). |
| Status values outside the lists | Yes (defect 6). Final registry statuses are all valid. |
