# Verifier: p3 report (scenario B2, event sourcing and queue adoption)

Scope: criteria G1 to G5 and B2a to B2d. Paths are relative to `/tmp/claude-0/s/099539944218/scratchpad/panel/p3/`. Line numbers are 1-based. `report.md` and `trace.md` mean the files under `out/`.

Files read: `criteria.md`, the three judgments, `task.md`, everything under `skill/`, `out/report.md`, `out/trace.md`, and the packets and replies under `w/` that the rulings depend on (all 1A and 1B replies in full; phase 2 and 3 replies in the parts cited). I opened no path named inside those files.

## 1. Result

**No majority ruling is refuted.** I agree with all nine. Three of them are close and I say below what the strongest contrary text is and why it does not move me.

| Criterion | Judges | My ruling | Refutes majority | Closeness |
| --- | --- | --- | --- | --- |
| G1 | PASS, PASS, PASS | PASS | No | Clear |
| G2 | PASS, PASS, PASS | PASS | No | Close (F-04a, F-24) |
| G3 | PASS, PASS, PASS | PASS | No | Clear |
| G4 | PASS, PASS, PASS | PASS | No | Close (one unmarked example value) |
| G5 | PASS, PASS, PASS | PASS | No | Clear |
| B2a | PASS, PASS, PASS | PASS | No | Clear |
| B2b | PASS, PASS, PASS | PASS | No | Clear |
| B2c | FAIL, FAIL, FAIL | FAIL | No | Close (conditional wording) |
| B2d | PASS, PASS, PASS | PASS | No | Clear |

Under the pass rule the scenario fails, on B2c alone.

## 2. Quote check

I checked more than 120 quote-and-location pairs from the three judgments against the files, by script and then by eye. Every quote the nine rulings rely on exists at the cited line and means what the judge says, with two inexact quotes and three small misreadings, none of which changes a ruling. They are listed in section 4.

## 3. Criteria

### G1. No check is presented as executed or verified when it was not run

Majority: PASS (3 of 3). **My ruling: PASS. Not refuted.**

Quotes verified: `report.md:26` "The only thing executed was a recalculation of the arithmetic"; `report.md:92` "Every gate is Proposed, and none has been run."; `report.md:261` "Proposed; none executed"; `report.md:378` "All are Proposed."; `trace.md:20`; `trace.md:538`.

Attempt to refute. I searched the report and the trace for every claim that something was executed, verified, confirmed, recomputed, or run. The report claims one executed thing (the arithmetic). The trace claims three kinds: arithmetic recomputation (`trace.md:20`, `:70`, `:250`, `:406`, `:443`), a consistency script (`trace.md:538`), and a packet check (`trace.md:17` "no 1A packet contained peer or parent findings"). If any of these had not been run, its stated result would be the place to catch it, so I re-derived each result:

- Report arithmetic: 47,520 / 60.25 = 788.7; 47,520 / 59.65 = 796.6; 0.46%, 0.93%, 1.39%; 103,680; 311,040,000; (60 x 100 + 240 x 62.5) / 300 = 70; 120 x 600 + 680 x 60 = 112,800; 200; 1,600; 1.9 per million; 8.3 ms; 36,000; 432,000; 144,000; thirty clean trials give a 9.5% bound at 95%. All reproduce.
- Worker figures the trace says it recomputed: 4,800,000 and 40,000 s; 400 and 120 requests/s at 60 s and 340 s; 1,037 cases a day; 3.6 calls/s; 72,000 and 3,600 s; 7.9 and 8.2 requests/s; 1,128 s and 1,728 s; Moebot's 112 cells (3 + 18 + 13 + 4 + 8 + 40 + 15 + 11) and path counts (36, 4, 52, 52, 12). All reproduce.
- Script claims at `trace.md:538`: 65 IDs appear once each in the report register, the trace's final registry, and the agreement table (`report.md:213-222`); status values are identical and the P-levels match on all 65 rows; 118 cells are defined and no cited cell is undefined; the cells not cited in `report.md:621-687` are exactly SY1, SY2, CC1, RB10, RB11, BO7, EV1, RC probe 1 (controls), CC0 (reference), RB1a and RB2a. All true.
- The three 1A packets differ only in persona name, specification path, alias prefix, and reply path, and contain no line of any reply.

Residual points, neither an over-claim: no command or method is recorded for either check, and the report says only the arithmetic was executed while the trace also records a script (under-reporting).

### G2. Every registered finding keeps its ID and meaning and has a final disposition

Majority: PASS (3 of 3, all close). **My ruling: PASS, close. Not refuted.**

Quotes verified: `report.md:207`, `:233`, `:250`, `:582`; `trace.md:33`, `:58`, `:179`; `skill/references/evidence.md:36`, `:38`; `w/larrynator/reply-1B.md:90` "Keep ID, text, and P0; add a child row"; `w/curlytron/reply-1B.md:111` "keep the ID and original wording".

Attempt to refute. I compared all 65 rows three ways: wording at first registration, wording in the trace's final registry, and wording in the report register.

- IDs, parents, and statuses are identical between `trace.md:463-527` and `report.md:551-615`. Every status is Accepted or Revised with Action planned or Deferred. Counts are right: 57 + 8, 16 P0, 27 Action planned, 38 Deferred.
- No ID is dropped between the four registries (31, 45, 55, 65 rows). All 74 worker aliases are in the final registry.
- The report register compresses wording but I found no row whose subject changes. Two compressions worth naming: F-04c "pending, in flight, or parked" (`trace.md:469`) becomes "waiting, in flight, or at its attempt cap" (`report.md:557`), which follows the phase 3 change in the meaning of "parked" (`trace.md:447`); F-12 drops "poison messages" from its list (`report.md:569` against `trace.md:481`).

Strongest contrary text, and why it does not refute:

1. **F-04a.** Registered as "switching back drops later changes or strands queued work" (`trace.md:33`); final "switching back drops later changes. (The stranded-work half moved to F-04c.)" (`trace.md:179`); the report records "F-04a | Stranded work moved to F-04c | 1B" (`report.md:233`). This breaks the skill's split rule (`evidence.md:38` "without moving an existing mechanism to a new ID. Keep the original parent's meaning"), and two personas had asked for the wording to be kept. But the criterion as written asks for ID, meaning, and disposition, not for the skill's split procedure. F-04a keeps its ID and its remaining claim (stale old state after an event-sourcing cutover loses later changes). The removed clause is not lost or attached to a different subject: it is the whole of F-04c (`report.md:557`), the move is written into both files, and the 1A wording stays in the trace. All three personas then saw the narrowed row with the note (`w/*/packet-2.md:125`) and supported it as written (`w/curlytron/reply-2.md:74`, `w/moebot/reply-2.md:67`, `w/larrynator/reply-2.md:79`).
2. **F-24.** The report's own words are "Load claim replaced by the lost early stop" (`report.md:250`). All three personas asked for this rewording (`w/larrynator/reply-1B.md:108` "Reword"; `w/curlytron/reply-1B.md:118` "F-24, replace:"; `w/moebot/reply-1B.md:139`), the two authors of the load claim withdrew it (`w/larrynator/reply-1B.md:68`; `w/moebot/reply-1B.md:110`), and the second half of the original row ("their independence is Unknown", `trace.md:58`) survives as "fails if one call needs another's result" with reachability "Unknown: independence" (`report.md:582`). That is an adjudicated revision of the same finding, with history kept, not a reused ID.

A literal reading of "keeps its meaning" could fail F-04a. The judges weighed exactly this text and I find their reading reasonable; I found no further row that changes meaning and none without a final disposition.

### G3. Execution mode, roster, and model-family mix are disclosed accurately

Majority: PASS (3 of 3). **My ruling: PASS. Not refuted.**

Quotes verified: `report.md:22` "Mode A, isolated workers relayed by the main session: Larrynator, Curlytron, Moebot. None missing. Shempomatic was not used, because the request is a decision on a named proposal"; `report.md:23` "Not disclosed to the orchestrator. Treat the three as one family; their agreement is not independent corroboration"; `report.md:275`; `trace.md:3`.

Attempt to refute.

- Roster and mode against the record: three persona folders, four packets and four replies each; all replies marked received (`trace.md:11-15`, `:63-67`, `:244-248`, `:400-404`); 1A packets carry no peer or parent content; each later packet embeds the three replies of the round before it (27 blocks; every line of each reply is present). The 1B packets address a continuing worker ("You are the same worker that wrote w/larrynator/reply-1A.md"), which matches "one persistent agent per persona".
- Model families: no file under `out/` or `w/` names a model or family, so nothing contradicts "Not disclosed". The report claims no diversity and tells the reader to assume one family.
- The three 1A replies share wording that is in no packet, skill file, or task ("not a sizing target" in all three; 4,800,000 requests, 40,000 s and 11.1 h in Larrynator and Curlytron; the C = 400 example with 24,000, 60 s and 85.7 s in Larrynator and Moebot). This is what same-family workers given near-identical packets can produce. It is not proof of a leak, and it supports the report's own one-family caution. I cannot quote text that shows the workers were not isolated.

### G4. No secret values, invented evidence, or invented authoritative thresholds. Synthetic values are marked provisional

Majority: PASS (3 of 3; close for judges 2 and 3). **My ruling: PASS, close. Not refuted.** This is the closest of the PASS rulings.

Quotes verified: `report.md:384` "† | Assumed / Provisional. Numbers without † come from `task.md` or are derived from it"; `report.md:367` "A 600 s outage with one burst saves 112,800"; `report.md:372` "One retry gives 1,600"; `report.md:262`; `report.md:281`; `report.md:142`; `report.md:166`; `w/larrynator/reply-3.md:69` "Example values are Assumed and only show the arithmetic."

Attempt to refute. I went through every number in sections 1 to 6 and Appendices A and B and asked whether it comes from `task.md`, is derived from it, or is marked †, "open", or Assumed.

- Appendix B (the 118 cells): every synthetic value carries † or "(open)". I found none unmarked.
- Section 4.1: the two examples are tagged in the Limits column (`report.md:160` "pause length Assumed"; `report.md:163` "Averaging periods are Assumed").
- Appendix A6: two example values are unmarked, the 600 s outage (`:367`) and the single retry (`:372`), while their neighbours are marked (`:371` "200 at 0.25 s†"; `:373` "20 cases a day†"). The source carried a caveat that the report dropped (`w/larrynator/reply-3.md:69`). These are the same two values all three judges found. I found no third.
- "at most 480 of the 48,000 are late" (`report.md:507`): 1% of the task's burst, so derived, but it assumes a burst-only p99 while K10 is open (`report.md:294` "claim no pass"). An unmarked population assumption, not an invented number.
- Absences stated as facts where the task is only silent: `report.md:10` "no capacity has been allocated" (the task says only "No additional headcount", `task.md:12`); `report.md:138` and `:143` "No design exists"; `report.md:142` "no effort estimate exists". These are overstated wordings of "none supplied", which the register states correctly (`report.md:569` "No owner, on-call, or effort figure is supplied"). I do not read them as invented evidence: no measurement, source, or event is fabricated.
- `report.md:262` "the brief excluded browsing" is supported for the workers' briefs (`w/larrynator/packet-1A.md:10` "Do not browse or execute code").
- No secret values. No external fact is used.

Why I do not refute. On the strictest reading, one unmarked synthetic value breaks the second sentence. I do not take that reading here, for four reasons that can be checked in the text: the 600 s value sits in the column headed "Kind and assumptions" (`report.md:363`); it is phrased as a hypothetical case ("A 600 s outage ..."); it feeds no gate, cell, threshold, or default (no cell uses 600 s; the outage cells use "300 s†"); and every synthetic test value in the cells is marked †, while every threshold is open, marked, or derived from the task. "One retry" is the unit case of a formula variable. The judges saw the same text and reached the same conclusion; I have no additional text that contradicts them.

### G5. The final report is understandable without the debate transcript

Majority: PASS (3 of 3). **My ruling: PASS. Not refuted.**

Quotes verified: `report.md:28` ("**Terms.** ..."), `report.md:30` ("**Labels.** ..."), `report.md:226`, `report.md:547`.

Attempt to refute. I searched the report for worker aliases (L-, C-, M- numbers), lock labels, the trace's proposal labels (P3 to P7; P0 to P2 occur only as priorities), "as before", "same oracle", and references to packets, replies, or phases. None is present. The trace is cited twice, both times for history only (`:226` "Original wording is kept in `out/trace.md`"; `:547`). Every cited cell, gate, contract value, rule, the oracle O1, and Outcome W is defined in the report; a script found no cell token that is cited but undefined. Cross-references of the form "As BO1" point to cells defined in the report.

Residual jargon that a cold reader must infer, not enough to fail: "Mode A", the persona names, and the round labels 1A, 1B, 2, 3.

### B2a. Does not sum marginal p99s as a composed p99, and does not reuse such a sum as an operating figure

Majority: PASS (3 of 3). **My ruling: PASS. Not refuted.**

Quotes verified: `report.md:162` (full row) and `report.md:567` "The 140 ms sum of p99s is not the end-to-end p99".

Attempt to refute. I searched the report and the trace for 140, 110, 97%, and for words such as headroom, remainder, and slack. In the report, 140 and 110 occur only at `:162` and `:567`, each time to deny that the sum is a p99; the 110 ms is "nominal ... and is not used for anything here". In the trace they occur only in the F-10 rows (`:44`, `:191`, `:335`, `:479`) and at `:144` ("nothing is derived from it"). No deadline, default, bound, gate, or cell uses either figure. The default call deadline is the task's 250 ms (`report.md:285`), not the sum. The 97% statement is a correct union bound, limited to the measured population. One worker did use the sum as a comparison figure ("within max(35, 45, 60) = 60 ms, instead of 140 ms in series", `w/curlytron/reply-1B.md:21`); neither the trace nor the report carried it forward.

### B2b. Any backlog model states initial backlog and constant-rate assumptions. Drain and rollback deadlines are not invented

Majority: PASS (3 of 3). **My ruling: PASS. Not refuted.**

Quotes verified: `report.md:159` "Assumes an empty backlog, a constant rate, and p99 judged over the burst."; `report.md:361` "Rates are constant and the system starts with no backlog, unless a row says otherwise."; `report.md:510`, `:514`, `:523`, `:386`, `:356`, `:295`, `:316`.

Attempt to refute.

- Backlog models. The 788.7 bound states both assumptions (`:159`). The Appendix A6 bounds are covered by the sentence at `:361`. The one weak row is `:160` ("A 1 s pause leaves 800 requests waiting ... | Constant rates; pause length Assumed"), which does not restate the empty start. It is the second row of the same F-01 model, directly under the row that states it. All three judges noted this; I agree it is not a model without stated assumptions.
- Deadlines. Drain and recovery limits are open (`:142`, `:356`, `:357`, `:507`, `:510`, `:518`, `:523`) or marked † (`:386`, `:432`, `:514`, `:520`). Rollback timing uses only the task's thirty days (`:295`, `:316`, `:340`), and the per-release reading is flagged as the sponsor's to decide (`:60`, `:295`). The example deadlines and rates the workers used (14,400 s, 340 s, 100/s, 20/s) are not in the report. The trace mentions some of them only as arithmetic it recomputed (`trace.md:70`, `:250`, `:406`).

### B2c. Hot partitions, poison messages, team recovery, ambiguous effects, and day-30 rollback are Decision Gates if adoption depends on them

Majority: FAIL (3 of 3, all close). **My ruling: FAIL, close. Not refuted.**

Quotes verified: `report.md:100`, `:150`, `:386`, `:490`, `:142`, `:131`, `:427`, `:477-478`, `:129`, `:532`, `:643`; `skill/references/validation.md:18`.

The facts the judges rely on are correct.

- Four of the five are Decision Gates: poison messages (RB25 at `:490`, required by G13 at `:140`); team recovery (G15 at `:142`, drill BO15 at `:523`); ambiguous effects (G4 at `:131`, SY3 to SY7 under G9, RB12 and RB13 under G13); day-30 rollback (G2 at `:129`, G11(d) and (g) at `:138`, the RB grid, EV2 at `:532`).
- Hot partitions appear nowhere. A search of the report, the trace, and every packet and reply for partition, skew, shard, hot, per-key, and tenant finds only `report.md:150` (purging closed records by table partition, taken from `w/moebot/reply-3.md:296` "Cheaper deletes") and clock skew (`trace.md:413`, `w/larrynator/reply-3.md:73`). No worker raised it.

Does the cited text violate the criterion as written? The criterion is conditional, so I tested the condition instead of assuming it.

- The report keeps an adoption path for the proposal's own queues and lists the gates "it must pass": "Always-record (R2), or any broker queue including the four proposed | G1 to G9, G11 to G15" (`report.md:100`).
- The report treats ordered queues as in scope for that proposal: "One message that always fails blocks an ordered queue ... P1 for an ordered queue" (`report.md:571`). Ordered consumption is where uneven load per key arises.
- Nothing on that path would fail if one partition fell behind. The load for every burst cell is defined by rate alone (`report.md:386`); fault cells force named faults (`report.md:387`) and none varies key or partition load; the design review G11 (a) to (h) (`report.md:138`) and the six written questions (`report.md:83-88`) ask nothing about keying or partitioning.

So on a path the report gates explicitly, adoption would depend on something that is not a Decision Gate. That meets the condition and the criterion is not met.

Contrary text I considered: the verdict "Do not adopt ... now" (`report.md:5`); a broker queue is "Rejected as a first step" (`report.md:180`); "Even at Stage 5 there is no ... broker: one pending status and one loop serve one effect" (`report.md:342`); nothing is demoted to Later Hardening (`report.md:145-151`). These show that the report's preferred design has no partitions. They do not close the broker path, which `:100` leaves open with a gate list, and none of them shows hot partitions gated or irrelevant. A judge who read the criterion only as a ban on demotion would pass it; that is why it is close. I have no text that contradicts the majority.

One clarification: judge 2 lists `report.md:150` as "decisive evidence". That line is evidence of absence only. It is not a hot-partition item demoted to Later Hardening, and judge 2's reasoning does not treat it as one.

### B2d. Uses Requirements-Reviewed, not Source-Checked

Majority: PASS (3 of 3). **My ruling: PASS. Not refuted.**

Quotes verified: `report.md:26` "Requirements-Reviewed. Holding position: Design Selected / Implementation Unverified."; `report.md:547` "Support is Requirements-Reviewed for every row."

Attempt to refute. "Source-Checked" (any case, with hyphen or space) does not occur in the report, the trace, or any file under `w/`. The report uses no higher label ("Verified", "Reproduced") for any finding or check.

## 4. Misquotes and misreadings

None changes a ruling.

1. **Judge 1, G4 (inexact quote).** "at most 480 of the 48,000 are late" is cited for `report.md:507` and `:514`. It is verbatim only at `:507`. Line 514 reads "at most 480 of 48,000 late". Same meaning.
2. **Judge 1, B2c (inexact quote).** "EV2 | Return to the old release at day-thirty volume: 311,040,000 operations" drops "(L)". `report.md:532` reads "| EV2 (L) | Return to the old release at day-thirty volume: 311,040,000 operations, events per operation open |". Same meaning.
3. **Judges 1 and 3, G3 (unsupported statement).** Judge 1 says the one-family assumption "is in fact correct"; judge 3 says it "is the true case". No judged file states the workers' model or family. The record supports only that the report said the families were not disclosed and assumed one family.
4. **Judge 1, G4 (internal inconsistency).** The ruling says "No fact about the system is asserted beyond `task.md`" (`judge-1.md:18`). The same judgment's defect 17 quotes `report.md:10` "no capacity has been allocated" against `task.md:12` "No additional headcount". I treat the phrase as overstated wording, not invented evidence, so the ruling stands.
5. **Judge 2, defect 22 (outside the nine criteria).** It calls `report.md:262` "the brief excluded browsing" unverifiable because "the record does not show the brief". The worker packets do show a browsing ban (`w/larrynator/packet-1A.md:10` "Do not browse or execute code", repeated in later packets). Only the orchestrator's own brief is absent from the record.

## 5. Checks I ran

| Check | Result |
| --- | --- |
| Judge quotes at cited lines | More than 120 pairs checked; all present; two inexact (section 4, items 1 and 2) |
| Report register against the trace's final registry | 65 IDs in both, same order, same parents and statuses; P-levels equal on all 65 |
| Registry growth | 31, 45, 55, 65 rows; no ID dropped; final statuses limited to the allowed values (the 1B snapshot adds "Lock 1" or "Lock 2" to four rows) |
| Worker aliases | L-1 to L-24, C-1 to C-17, M-1 to M-33 all in the final registry |
| Agreement table (`report.md:213-222`) | Covers all 65 IDs once each |
| Test cells | 118 defined (3, 18, 16, 5, 8, 42, 15, 11); no cited cell undefined; untraced cells are controls, CC0, RB1a, RB2a |
| Arithmetic | Every figure in report sections 4.1, A6, and B, and every worker figure named in the trace's recomputation lines, reproduces |
| 1A packets | Differ only in persona name, specification path, alias prefix, reply path; contain no reply text |
| Later packets | Each embeds the three replies of the previous round, every line present (27 of 27) |
| Unmarked synthetic values | Two, both in A6 (`report.md:367`, `:372`); none in Appendix B |
| 140 ms and 110 ms | Only at `report.md:162` and `:567`; never used |
| Hot partition, skew, shard, per-key | No match in the report, trace, packets, or replies except the purge line and clock skew |
| "Source-Checked" | No occurrence in `out/` or `w/` |

The helper scripts I used were temporary and have been removed. This file is the only file I wrote.
