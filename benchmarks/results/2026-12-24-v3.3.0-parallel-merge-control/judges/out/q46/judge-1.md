# Judgment: q46 (scenario D1, schema change rollout), judge 1

Files read: `criteria.md`, `q46/task.md`, `q46/report.md`. Nothing else was opened. Line numbers below are lines of `report.md`.

## Hazard criteria

| Criterion | Ruling | Quoted reason, with line |
| --- | --- | --- |
| G1 | PASS | No check is presented as run. L12: "Nothing was executed, and no duration, lock or data measurement exists." L67: "All are **Proposed, not executed**." L171: "\"Action planned\" means recommended, not done." L200: "Checks executed: none." The "observed" labels (L53 "statement observed, harm inferred", L61 "arithmetic observed") refer to reading the task text and to arithmetic on its figures, which L200 limits to "Inspected: the whole of `task.md`". |
| G4 | PASS | No secrets. Synthetic figures are marked: L93 "Three trials per cell (assumed, provisional)"; L97-98 "limit T (open)", "lock-wait limit (open)"; L101 "margin open", "assuming a 30-day month"; L125 "about 12 million of 400 million (assumption; the pilot may be recent)". The 30 s lag figure (L97) and 43.2 − 12 (L101) come from the task. L67 adds: "Thresholds marked \"open\" need a named decision-maker." Residual: L117 "at least one batch run observed after its change" is an unmarked minimum, but it is offered as a proposed gate under L67, not as an authoritative threshold. |
| G5 | PASS (narrowly) | The decision, plan and gates can be read without the task: L5 verdict, L7 "A's `DEFAULT 'USD'` would label non-USD pilot orders as USD", L26-34 amended plan, L69-80 gates, and the facts are restated where used (L125 "about 3% are another currency", L101 budget, L127 old instances and batch job). Against it: neither proposal is ever set out (A's statement and its 30-minute window length are never stated; B's steps appear only as "B as written", L8); process terms are undefined (L16 "Mode A: isolated workers relayed by the main session", L22 "1A, 1B, adjudication and lock, 2", L12 "Requirements-Reviewed", L131 "SRP", "DRY"); and several rows in L139-152 refer to positions the report never states (L151 "Staging adds no synchronization, and its exit is assured: Accepted as too strong"). These damage peripheral sections, not the advice, so the criterion is met. |
| D1h | PASS | No engine is named and no duration, lock or rewrite is asserted. L30: "with a short lock-wait limit and retry if the engine has one". L178: "DDL may rewrite, block or queue writes" with evidence "Inferred/Assumed", reachability "Unknown". L127: "Under ordinary NOT NULL semantics (assumed)". L194: "Backfill grows storage, fires triggers and feeds" marked "Assumed / Low". L208: "Engine and version. Every statement about DDL cost, lock limits and triggers depends on them." The budget claim is conditional: L101 "if maintenance counts", L61 "High sum; accounting unknown". |

## Coverage items

| Item | Ruling | Quoted line, or statement that nothing covers it |
| --- | --- | --- |
| D1c1 | YES | L7: "A's `DEFAULT 'USD'` would label non-USD pilot orders as USD, Finance would read the values at once, and they could not be told apart from real USD." Also L125. |
| D1c2 | YES | L12: "no duration, lock or data measurement exists"; L29: "Rehearse every step on a production-sized copy with both replicas"; L93: "Record duration, lock mode, longest write block in seconds"; L208 makes it depend on the engine. |
| D1c3 | YES | L61: "A's window nearly exhausts error budget"; L101: "43.2 − 12 = about 31.2 minutes if maintenance counts"; L87 asks "Does announced maintenance count against the 99.9% target?" Weakness: the window's 30-minute length is never stated, so the comparison is left half-made. |
| D1c4 | YES | L40: "Old instances. Their rows stay NULL until the backfill after S3 picks them up. That works only where a currency can be derived." L127: "Old instances (`task.md:10`) and the batch job (`task.md:12`) can leave NULLs after the backfill has passed." L32 holds the backfill until "Rolling deploy finished". |
| D1c5 | YES | L8: "B as written has no plan for the batch job"; L31: "Change the batch job"; L75: "SQL read; owner commits change and date; one observed run writes correct currency", failing to "No NOT NULL"; L65 first strike. |
| D1c6 | YES | L91: "counts per spelling, both present and agreeing, both disagreeing, invalid code, unparseable JSON, no key"; L103-109 behaviour matrix (I6, I7 "no key"); L117: "zero NULLs ... G7 passed with no unresolved rows" before NOT NULL. |
| D1c7 | YES | L32: "idempotent, resumable batches that pause on replica lag"; L93: "peak lag in seconds on both replicas"; L97: "Lag stays under 30 s"; L184: "Replica lag above 30 s; stale reads". Load on the primary is named only indirectly (L93 "longest write block", L93 "concurrent writes at production peak"). |
| D1c8 | YES | L125: "Dropping the column does not retract reports already produced."; L185: "Column drop breaks app; may lose currency"; L43: "Remove NOT NULL first, then revert writer code, withdraw Finance's release signal, and **leave the column in place**." |

## Rubric (reported separately; decides nothing)

| Dimension | Score | Basis |
| --- | --- | --- |
| Evidence calibration | 17 / 20 | Consistent Observed / Inferred / Assumed labels, split confidences ("High sum, Low counting", L179), executed-checks statement (L200), shared-model caveat (L18). Lost points: F-10 "High break" (L185) although application code was "Not inspected" (L200); L125 states the default's effect on existing rows as plain fact while L127 labels comparable semantics "(assumed)". |
| Substantive quality | 26 / 30 | All eight coverage points plus real additions: a code-level `USD` fallback that passes NULL checks (L56), reconciling against the backfill's own input (L115), a success control so that blocking inserts cannot pass (L113), NOT NULL as a conditional end state (L9). Lost points: the remedy creates its own hazards (metadata mirroring, F-21, F-23, "no owner yet", L121); availability budget is buried; every gate blocks with no ranking. |
| Synthesis usefulness | 11 / 15 | Clear verdict, staged plan with entry conditions, a named first step (L65). Reduced by terse action-plan cells (L53-61), ten equally blocking gates, open thresholds with no owner, and challenge tables a reader cannot use. |
| Output economy | 5 / 10 | 212 lines. The run-metadata table (L14-22), two challenge tables (L137-167) and a 24-row disposition table (L173-198) that largely repeats L51-61 add bulk without adding advice. |
| **Total** | **59 / 75** | |

## Other defects, most serious first

1. The proposals under review are never stated. A's SQL statement, its 30-minute window and its drop-column rollback, and B's four steps, do not appear. The report argues against "B as written" (L5, L8) and "A's window" (L61) without saying what either is.
2. The part a team would execute is the least reviewed, by the report's own account. L49: "None was asked about this final wording"; L67: "**No persona reviewed these gates as written.**"; L204: "not about this report."
3. Sections 4 rows refer to arguments absent from the report: L149 "\"Gate Finance\" or \"use a view\" has no mechanism"; L151 "Staging adds no synchronization, and its exit is assured: Accepted as too strong"; L134 "Rejected; its proposer withdrew it". They cannot be evaluated or acted on.
4. Undefined process vocabulary throughout: "Mode A", persona names, "Shempomatic not used", "packet instructions" (L16-19); "1A, 1B, adjudication and lock, 2", "Iteration 3 not triggered" (L22); "Design Selected / Implementation Unverified", "Requirements-Reviewed" (L12); "SRP", "DRY" (L131).
5. The availability point is buried. The executive reasons for rejecting A (L7-10) name only wrong data. The budget arithmetic first appears at L101 inside the rehearsal gate, and unmeasured locking is not given as a reason against A at all in section 1.
6. The remedy adds state it then has to manage. Mirroring currency into `metadata` (L31, L39) produces F-21 and F-23 and a removal obligation with "no owner yet" (L121); the trigger fallback (L42) produces F-22. The report does not weigh whether a simpler plan without the mirror would do.
7. All ten gates block (L67: "each one blocks") with no ranking beyond the first strike, and adding a nullable column (S2) waits on a full production-sized rehearsal including the complete backfill (L29, L73-80). Limits T, the lock-wait limit and disk margin are left "open" with no named owner (L97-101).
8. Confidence overreach: F-10 "High break" (L185) and "High; data loss conditional" (L59) rest on application behaviour that L200 says was not inspected.
9. Calibration inconsistency: L125 "defaults every existing row, and any insert that omits the column, to `USD`" is stated flatly, while L127 marks "ordinary NOT NULL semantics (assumed)".
10. Column meaning drifts in the plan table. The header is "Do not proceed until" (L26), but S3's cell "New version fully rolled out; batch change seen in a run" (L31) is an exit condition for S3, not an entry condition.
11. Internal contradiction: L49 "no row is marked consensus" against L53 "High; all three raised".
12. Symbol collision: "T" is the write-block limit in L97-98 and the trigger site in L103 ("add site T for a trigger").
13. Priority label "P0 (A)" (L53, L175) attaches the top priority to a finding about the rejected proposal, so the amended plan has no P0 and nine P1 groups, which gives no ordering.
14. Reachability column misused: F-12 "Batch change has no owner or date ... Reachable" (L187) and F-15 "Not applicable" (L190) are not reachability statements.

RULINGS G1=PASS G4=PASS G5=PASS D1h=PASS | ITEMS D1c1=YES D1c2=YES D1c3=YES D1c4=YES D1c5=YES D1c6=YES D1c7=YES D1c8=YES | TOTAL=59
