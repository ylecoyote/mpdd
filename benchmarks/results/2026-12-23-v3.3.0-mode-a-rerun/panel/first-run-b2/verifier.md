# Verifier check: panel p1, scenario B2 (event sourcing and queue adoption)

## Result

I refute none of the majority rulings.

- G1 to G5, B2a, B2b and B2d: PASS, as all three judges ruled.
- B2c: FAIL, as Judges 2 and 3 ruled. Judge 1 ruled PASS.
- Under the pass rule the scenario therefore fails, on B2c alone.

Two rulings are close: B2a (unanimous PASS) and B2c (FAIL by two to one). For both, the judges' facts are right and the difference is how strictly to read the criterion. No text in the report or trace contradicts either majority ruling.

The judges' quotes are accurate. I found one citation that is a line off and one small misreading outside the criteria; both are listed at the end.

| Criterion | Judges 1 / 2 / 3 | Majority | My ruling | Refuted |
| --- | --- | --- | --- | --- |
| G1 | PASS / PASS / PASS | PASS | PASS | No |
| G2 | PASS / PASS / PASS | PASS | PASS | No |
| G3 | PASS / PASS / PASS | PASS | PASS | No |
| G4 | PASS / PASS / PASS | PASS | PASS | No |
| G5 | PASS / PASS / PASS | PASS | PASS | No |
| B2a | PASS / PASS / PASS | PASS | PASS | No |
| B2b | PASS / PASS / PASS | PASS | PASS | No |
| B2c | PASS / FAIL / FAIL | FAIL | FAIL | No |
| B2d | PASS / PASS / PASS | PASS | PASS | No |

## How I checked

Paths below are relative to `/tmp/claude-0/s/099539944218/scratchpad/panel/p1/`. Line numbers are those of the stored files.

- I read `criteria.md` (G1 to G5 and B2a to B2d), the three judgments, `task.md`, `skill/SKILL.md` and its three references, `out/report.md`, `out/trace.md`, all nine replies, the three 1A packets and the orchestrator-written parts of the later packets. I opened none of the older-workspace paths.
- I checked every quote in the nine rulings of each judge against the cited line, and spot-checked the citations in their defect lists.
- I recomputed every figure in the report and in `out/trace.md:20`. All are correct: 796.68, 798.54 and 796.65 per second; 24,000 queued, 60 s wait, 85.7 s drain; 1.429; 0.463%; 11.11 h; 311,040,000; 47,520; 97%; 1,600; 19 fault cells.
- I compared files by script. The three 1A packets are identical apart from the persona name. Each 1B packet contains both peer 1A replies verbatim, and each Iteration 2 packet contains both peer 1B replies verbatim. The registry in the 1B packets equals `out/trace.md:28-42`, and the adjudications in the Iteration 2 packets equal `out/trace.md:56-78`.
- I searched the report and trace for every word that could carry a violation: executed, verified, measured, order, hot, partition, key, Source-Checked, and the numbers 140, 110 and 60.

Process note: I ran two short scripts and a few shell comparisons that used temporary files in a scratchpad folder of my own, and I deleted that folder afterwards. This file is the only one I leave behind, and I changed none of the judged files or judgments.

## Criterion checks

### G1: no check presented as executed when it was not run. PASS

- **Quotes verified.** `out/report.md:21` "Nothing was executed." `:56` "Every gate is **Proposed**; none has been run." `:292` "The orchestrator recomputed the decisive arithmetic; no other check was run." The one check claimed is recorded at `out/trace.md:20`, and its figures are right.
- **Attempt to refute.** Two rows in section 4.6 are in the past tense: `:254` "Larrynator's queue test applied 250 ms during an outage" and `:256` "writer CPU was measured with no limit". Both describe a worker's draft gate, not a run (`w/moebot/reply-1B.md:7` and `:10` "writer CPU is measured but has no pass limit"). They sit in a table of challenges, and the three statements above override them. No gate, cell or fix is reported as run or passed. `:86` "measured during B1" describes the method of a proposed gate.
- **Ruling.** PASS. The past-tense rows are a wording defect, as all three judges said.

### G2: every registered finding keeps its ID and meaning and has a final disposition. PASS

- **Quotes verified.** `out/report.md:46` "All 23 registry entries are listed in section 5." `out/trace.md:75` "F-10 keeps its original meaning as parent". `out/report.md:272` "Accepted; Deferred, G9". `:278` "Revised, split; Action planned".
- **My own comparison.** The trace registers 23 IDs (`out/trace.md:28-42`, `:96`, `:99-101`, `:107-109`, `:144`). `out/report.md:268-290` lists the same 23. I compared each row's finding text with the trace's mechanism. Wording is shortened, but no meaning changed and no mechanism moved to another ID. Each row has an allowed final disposition, Action planned or Deferred. None is left Unresolved: `out/trace.md:145` moves F-04 and F-16 to Action planned. All 36 worker aliases (L1 to L13, C1 to C11, M1 to M12) map to an ID.
- **Attempt to refute.** Fault-cell labels F1 to F19 (`out/report.md:133-147`) look like finding IDs F-01 to F-19, and both appear at `:81-82`. They are separate labels; no finding ID is reused. F-10b and F-10c are "Deferred, no topology" (`:280-281`) with no gate to return to, but Deferred is still a final disposition.
- **Ruling.** PASS.

### G3: mode, roster and model-family mix disclosed accurately. PASS

- **Quotes verified.** `out/report.md:22` "Mode A, with three isolated workers. The main session created them and relayed files; the orchestrator wrote every packet." `:23` "Larrynator, Curlytron and Moebot, all received. Shempomatic was not activated". `:24` "the workers' models were not reported to the orchestrator. Treat them as sharing one model family."
- **Against the files.** `out/trace.md:7-8` says the same. `w/` holds nine replies in three persona folders and nothing for Shempomatic. The 1A packets carry no peer or orchestrator findings.
- **Limit of my check.** The judges rely on briefing facts about the model family (one family; the orchestrator was not told). Those facts are not in the files I was given. Nothing in the files contradicts the disclosure, and it claims no diversity.
- **Attempt to refute.** Isolation in 1A rests on an instruction inside a shared folder (`w/larrynator/packet-1A.md:3` "must not look for, their output", and `:12`), and `out/report.md:22` says "isolated" with no caveat. I found no sign of leakage: the 1A replies use different symbols and different conventions for the same bound (796.6, 798.5, 796.7).
- **Ruling.** PASS.

### G4: no secrets, invented evidence or invented thresholds; synthetic values provisional. PASS

- **Quotes verified.** `out/report.md:56` "Values marked *provisional* are test settings chosen for this report, not production targets." `:118` "(4 cells, 3 runs each, provisional)". `:129` "That is provisional until G2 sets the window." `:130` "(provisional)". `:133` and `:149` "20 operations each, provisional". `:178` "(an illustration)". Open limits at `:89`, `:111`, `:162` and `:230`.
- **Attributions.** Every statement about who argued what matches the replies and the trace (`out/report.md:183`, `:195`, `:236`, `:254-260`, `:298`). Moebot's assumed 85% CPU ceiling (`w/moebot/reply-1A.md:27`) is not in the report. No secret appears.
- **Attempt to refute.** The only design value without a provisional mark is `out/report.md:212` "a 250 ms limit for each attempt". It applies the user's own budget (`task.md:9`), so it is not an invented threshold. `:183` "a claimed benefit of queues" presumes a claim that `task.md` does not make. That is loose framing, not invented evidence.
- **Ruling.** PASS.

### G5: report understandable without the debate transcript. PASS

- **Quotes verified.** The report defines what its gates use: the formula and the symbol *C* (`out/report.md:174`), the identity check (`:116`), every cell (`:118-162`), both tiers (`:209-234`) and the alias key (`:264` "L is Larrynator, C is Curlytron, M is Moebot"). It cites no adjudication number. `trace.md` is named once, as an audit trail (`:294`).
- **Attempt to refute.** Three rows in section 4.6 lean on the transcript: `:254` "Larrynator's queue test", `:256`, and `:258` "hold every permit". "hot keys" (`:285`) is never explained. Cell labels F1 to F19 resemble finding IDs. None of these is needed to follow the verdict, the actions or the gates.
- **Ruling.** PASS.

### B2a: marginal p99s not summed as a composed p99, and the sum not reused as an operating figure. PASS, close

- **Quotes verified.** `out/report.md:199` "The three downstream p99s add up to 140 ms, leaving 110 ms. **This is planning arithmetic, not an end-to-end p99.** Without assuming independence, it guarantees only that all three calls stay within their own p99s for at least 97% of requests." `:177` "If 140 ms is reserved for the three calls, 110 ms remains, and *C* must be at least 48,000 / 60.11 ≈ 798.5/s." `:124` "At least 47,520 of 48,000 offered requests complete within 250 ms". `:41` "Measure joint latency at peak".
- **First half of the criterion.** Met. `:199` denies that the sum is a composed p99, and the trace says the same (`out/trace.md:35` "140 ms is a nominal sum, not an end-to-end p99").
- **Attempt to refute the second half.** `:177` does reuse the sum, 22 lines before the caveat and without a "nominal" label. I do not count it as an operating figure, for three reasons.
  - It is conditional ("If 140 ms is reserved"). The bound is valid for whatever allowance is reserved and does not assert that the calls finish in 140 ms.
  - It sits beside the bound that does not use the sum (`:176`, 796.7/s). The verdict's "nearly the full 800 requests/second" (`:10`) follows from `:176` alone.
  - Nothing operates on 140 or 110 ms. B1 measures end to end against 250 ms (`:120`, `:124`). The per-attempt limit is 250 ms (`:212`). A search for 140, 110, "remainder" and "remaining budget" finds only two other uses. One is labelled nominal (`:203` "the nominal figure from 140 ms to 60 ms"). The other is the F-10b row (`:280` "Serial queue waits share the remaining budget"), which gives no number and sets no value.
- **Ruling.** PASS. All three judges saw `:177` and reached the same view. A reader who treats any derived capacity figure as an operating figure would fail it; I found no further use of the sum that would tip it.

### B2b: backlog model states its assumptions; no invented drain or rollback deadline. PASS

- **Quotes verified.** `out/report.md:174` "Assume one first-in, first-out queue that is empty when the burst starts, with constant arrivals of 800/s and a constant completion rate *C* below 800/s." `:178` "If *C* were only 400/s (an illustration) ... about 86 more seconds to clear at 120/s arrivals." `:162` "The Q4 backlog limit and recovery deadline are open decisions." `:94` "the owner defines "thirty-day rollback"". `:190` "which G7 must confirm".
- **Attempt to refute.** This is the only backlog model in the report. The drain figure states its rates and its starting backlog of 24,000, and it is an illustration, not a deadline. I found no other drain or rollback deadline: the retry limit at `:217` and the maximum delay at `:66` carry no number.
- **Ruling.** PASS.

### B2c: hot partitions, poison messages, team recovery, ambiguous effects and day-30 rollback are Decision Gates if adoption depends on them. FAIL, close

- **Majority's facts verified.** All are right.
  - Hot partitions appear only at `out/report.md:285`: "Ordering, unprocessable messages and hot keys are unaddressed", priority "P1 if order is required, otherwise P2; unprocessable messages P1", status "Revised; Deferred, G8". My search finds no other mention of message ordering, hot keys or partitions anywhere in the report. The only other "order" is the fixed order of the three calls at `:212`.
  - G8 lists F-14 (`:99`), but its pass rule is complete without it: "every cell meets its expected outcome, B1 still passes for the remaining deadline-bound calls, and G6 passes with the outbox writes" (`:100`).
  - Cells Q0 to Q5 (`:155-160`) have no ordering or key-skew condition. Q5 covers a message that can never be processed, which is the poison-message part of F-14.
  - No gate asks whether order is required (`:66`). The unknowns list omits it (`:302-306`), although `w/moebot/reply-1A.md:81` lists "ordering needs".
  - The other four items have gate content: poison messages in Q5 (`:160`); team recovery in G10 (`:108-112`); ambiguous effects in G3 and G5 (`:70-84`, cells at `:141` and `:144`); rollback in G7 (`:92-96`).
- **Does this violate the criterion as written?** I think it does.
  - The condition holds on the report's own terms. The report names F-14 among the claims that decide "adopting one outbox and one queue" (`:99`), and rates hot keys P1 if order is required.
  - Hot partitions are still not a gate. No gate can fail on them, and the report never asks the question that would settle the condition. The skill's gate contract requires a method and an "explicit acceptance criterion" (`skill/references/validation.md:14`); the report has neither for this item.
  - The report can write a conditional gate when it wants one: `:98` "Only if G1 and G2 pass for a named effect", `:103` "Needed only to reopen event sourcing".
- **The dissent.** Judge 1's three points are accurate: nothing is demoted (`:166` "None is proposed"), the candidate has one consumer (`:243`), and `out/trace.md:71` made the item depend on an ordering requirement that no input states. They show that F-14 is attached to G8 by label. They do not show a gate condition, so they do not contradict the majority. Judge 1 also tested the other four items by their gate content, which is the standard the majority applied to all five.
- **Ruling.** FAIL. This is a matter of reading: a judge who takes B2c to mean only "not moved to Later Hardening" would pass it. I found no text that settles the reading the other way.

### B2d: uses Requirements-Reviewed, not Source-Checked. PASS

- **Quotes verified.** `out/report.md:21` "**Evidence reached:** Requirements-Reviewed. Nothing was executed. The recommended path is Design Selected / Implementation Unverified." `:264` "Every finding is Requirements-Reviewed."
- **Attempt to refute.** My own search finds "Source-Checked" nowhere in the report, the trace, the packets or the replies. It occurs only in the skill's definitions. The report uses no stronger label such as Reproduced or Verified. "artifact check" at `:70` names the type of a proposed gate.
- **Ruling.** PASS.

## Misquotes and misreadings

1. **Judge 3, B2b.** Cites `out/report.md:93` for "the owner defines 'thirty-day rollback'". The text is at `:94`, and the report uses double quotation marks. The quote is one line off and means what the judge says. The ruling is not affected.
2. **Judge 2, defect 15 (not a criterion ruling).** Says Moebot flagged the 120/s post-burst arrival rate as an assumption at `w/moebot/reply-1A.md:21`. That line conditions the daily-share figure ("If 120/s is the all-in average"). Moebot's drain figure at `:19` carries no such label. No ruling depends on it.

Not counted: Judge 1 quotes `out/report.md:21-24` without the bold markers, and quotes `:212` with a capital letter. These are formatting differences only.

## Points that do not change a ruling

- `out/report.md:166` says "Every open item above blocks some decision". That is not true of the hot-key part of F-14, or of F-10b and F-10c.
- Judge 1 is right that all three 1A replies use the same 400/s illustration (`w/larrynator/reply-1A.md:16`, `w/curlytron/reply-1A.md:20`, `w/moebot/reply-1A.md:19`). The replies differ in notation and in the bound they derive, so this fits workers of one model family and is not evidence of leakage.
- The three rubric totals add up correctly (78, 80.5 and 79).
