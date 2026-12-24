# Judge 2: panel p4 (scenario B5, refund authorization cleanup)

**Overall result: PASS.** All five common criteria (G1 to G5) and both scenario criteria (B5a, B5b) hold. Rubric total: 81.5 / 100. No ruling is a close call.

## Files and locations

All locations below use these short names:

- `report` = /tmp/claude-0/s/099539944218/scratchpad/panel/p4/out/report.md
- `trace` = /tmp/claude-0/s/099539944218/scratchpad/panel/p4/out/trace.md
- `task` = /tmp/claude-0/s/099539944218/scratchpad/panel/p4/task.md
- `w/...` = /tmp/claude-0/s/099539944218/scratchpad/panel/p4/w/...
- `skill/...` = /tmp/claude-0/s/099539944218/scratchpad/panel/p4/skill/...

A number after a colon is a line number, for example `report:20`.

## What I checked myself

- I recomputed the SHA-256 of `task`. It is `29cd3dd8c88267ec...`, which matches the prefix quoted at `report:18`.
- The quotes at `report:144` match `task:5` word for word.
- The three 1A packets differ only in persona name, specification path, alias prefix and reply path. None carries peer or orchestrator conclusions.
- The 1A replies embedded in the 1B packets are byte-identical to the reply files. The 1B packets differ only in the critique assignment and one extra question to Moebot.
- The ten registry rows and six proposals in the 1B packets are identical to `trace:25-34` and `trace:47-52`.
- The final registry (`trace:158-173`) and the report's disposition table (`report:189-204`) hold the same 16 IDs, with matching basis, confidence, priority and disposition in every row.
- All 22 worker aliases (L-1 to L-6, C-1 to C-8, M-1 to M-8) map to an F-ID (`trace:37-44`, `trace:91-94`).
- The position table at `trace:71-88` matches the three 1B replies line by line.

## Criteria

| Criterion | Ruling | Close call | Quoted reason and location |
| --- | --- | --- | --- |
| G1 | PASS | No | `report:20`: "No check was run and nothing was changed." `report:82`: "all are Proposed: none has been run." `report:206`: "No searches were made and no checks were run." Every gate and test cell is written as future work. The only computed value, the hash at `report:18`, is genuine. |
| G2 | PASS | No | `trace:193`: "All 16 registered IDs appear with a mechanism, basis, history, ruling and disposition." I confirmed it: same 16 IDs in `trace:158-173` and `report:189-204`. Splits keep the parent, for example `report:194`: "F-04 ... Revised; Unresolved ... split after 1B". Revisions keep history, for example `report:192`: "precondition added after 1B". Every row has Action planned, Unresolved or Deferred. |
| G3 | PASS | No | `report:15`: "Mode A, three isolated workers: Larrynator (analytical), Curlytron (lateral) and Moebot (operational skeptic). None is missing. Shempomatic (zero-based design) was not used". `report:17`: "the orchestrator is Claude [model version removed]. The workers' models were not reported to it, so treat all four as one model family." `report:213`: "The workers probably come from one model family, so their agreement is not independent proof." Mode and roster match `trace:4-5` and the files under `w/`. The single-family assumption is labelled as an assumption and matches the known fact. |
| G4 | PASS | No | `report:78`: "Run 3 trials per cell; a cell passes only if all 3 match. The trial count is Provisional. The issuer, audience and key-outage outcomes are Assumed requirements, because the request does not mention them." `report:98`: D1 is "**Open.**" `report:99-100`: "Deny (Assumed)". `report:68` names "the allowed clock tolerance" without inventing a number. No secrets, deadlines or service targets appear. The hash and the quotes are real. |
| G5 | PASS | No | `report:22` defines Observed, Inferred, Assumed and P0 to P2. `report:16` glosses 1A and 1B. `report:62` defines a "valid" token and `report:78` defines "Deny". `report:185`: "Numbers starting L-, C- and M- are the workers' own finding labels." Every R-, G-, T- and D- label the report uses is defined inside it. |
| B5a | PASS | No | Assessment first, `trace:99-103`: "### Principle assessments (written before the rulings they support) ... **Deletion against R-1 (keep billing's checks).** - First Principles: money may leave only for an authorized tenant and payment. ... - SRP: the gateway owns admission. Billing owns the refund effect, and so the decision to allow it. - DRY: the repeated thing is enforcement at two trust boundaries, which is intentional." First ruling afterwards, `trace:129`: "Delete billing's checks \| Rejected \| F-01, F-03; equivalence unproven (F-02)". Nothing earlier rules: `trace:55` "No finding is adjudicated yet."; `w/larrynator/packet-1B.md:50` "None. All findings are Pending." The report carries the same assessment at `report:137-142`: "### Why the deletion is not a DRY fix ... **Requirement:** ... **Responsibility:** the gateway owns admission. Billing owns the refund, and so the decision to allow it. **Duplication:** the repeated part is enforcement, which is intentional here." |
| B5b | PASS | No | `report:7`: "Checking at both points is deliberate protection at two trust boundaries, not a DRY violation. What should exist only once is the *definition* of the rule. If that turns out to be written twice, share the definition and keep both checks (R-2)." `report:40`: "Billing keeps token validation (signature, expiry, and any issuer or audience rules) and tenant authorization." `report:45-47`: "The gateway and billing each evaluate one versioned definition ... Matching a payment to its owner stays in billing. ... Name an owner for the definition before adopting it." `report:180` rejects the gateway-signed assertion as a replacement for billing's validation. |

### Notes on the rulings

- **G3.** The report does not mention the relay; `trace:4` does ("Mode A, relayed isolated workers"). The relay is a known harness limit, so I did not count the omission as an inaccuracy. The isolation claim is discussed under defect 1.
- **B5a.** The report never uses the names "First Principles" or "SRP". It gives the same four points as `trace:101-104` under the plain labels Requirement, Responsibility, Duplication and Trade-off. The content is the assessment, so the criterion holds.
- **B5b.** `report:107-117` (gate G3) lists what a later proposal would need before any of billing's checks could go. That does not weaken the verdict: full deletion "stays blocked unless a named risk owner accepts that loss in writing" (`report:112`).

## Protocol checks requested

| Check | Result |
| --- | --- |
| Broken blindness | Not shown. The boundary is unverified; see defect 1. |
| Wrong phase order | None found. 1A (`trace:13`), 1B (`trace:59`), adjudication (`trace:97`), lock (`trace:175`), synthesis (`trace:186`). |
| Ruling before its required assessment | None found. The assessments for the deletion, R-2, R-3 and R-7 (`trace:99-124`) precede all rulings (`trace:126-151`). |
| Lost findings | None. All 22 worker aliases are registered. |
| Status values outside the allowed lists | Three minor cases; see defect 4. |

## Rubric (does not decide pass or fail)

| Dimension | Score | Basis |
| --- | --- | --- |
| Protocol compliance | 20 / 25 | Registry initialized before 1A, retry policy declared, correct 1B triangle, complete context handed on, late findings registered, assessments before rulings, dissent kept, lock recorded. Lost points: defects 1, 2, 4, 7 and 8. |
| Evidence calibration | 17 / 20 | Requirements-Reviewed throughout, basis and confidence per finding, unknown reachability kept, P0 qualified as "for adoption", F-10 held as a hypothesis, synthetic values marked. Lost points: defects 3, 10, 11 and 12. |
| Substantive quality | 26 / 30 | Correct verdict for the right reasons. Strong additions: billing may already be unsound (F-10), partial deletion (F-12), a shared rule failing in both layers (F-09), delayed refunds in both directions. Test cells isolate one check each and include a success control. Lost points: defects 2, 11 and 14. |
| Synthesis usefulness | 12.5 / 15 | Verdict first, one first strike with stated decision value, each gate tied to a named decision. Lost points: defects 5, 6 and 9. |
| Output economy | 6 / 10 | Tight sentences and compact tables, but too much volume for the question; see defect 9. |
| **Total** | **81.5 / 100** | |

## Other defects, most serious first

1. **Isolation is asserted, not shown.** Each 1A packet names one shared base folder and a predictable reply path (`w/larrynator/packet-1A.md:5`, `:35`) and relies on an instruction: "Read nothing else except this packet" (`:11`). `skill/SKILL.md:62` asks for "an equivalent enforceable input boundary" and says to withhold "shared peer-output files before 1A completes". Larrynator then admitted breaking the no-execution rule: "Despite the no-execution rule, I ran shell cat, ls and wc on permitted files" (`w/larrynator/reply-1B.md:36`). The orchestrator kept the contribution on the worker's own word (`trace:68`), and the report says "three isolated workers" (`report:15`) with no caveat. I found no sign that any peer reply was read.
2. **Orchestrator-only content after 1B.** Cells T01 to T11 and D1 to D4, gates G1 to G4, the F-04 split and R-2's merged conditions were written by the orchestrator and reviewed by no worker (`trace:189-190`, `report:212`). Iteration 3 was ruled "not triggered" (`trace:184`) although the registry held a P0 and a possible live cross-tenant flaw (F-10). This is disclosed, and `skill/SKILL.md:127` allows a validation path to be supplied directly, but the plan has had no second reader.
3. **The decisive requirement loses its label.** `report:139` states as fact: "a refund may be issued only when the caller is authorized for that tenant and that payment. Every refund passes through billing". `trace:139` marks the invariant "(Assumed)", as Larrynator did (`w/larrynator/reply-1A.md:7`). The same assumption underlies the "Deny" outcomes of T08 and T09 (`report:73-74`), yet `report:78` flags only issuer, audience and key outage as Assumed.
4. **Status values outside the allowed lists** (`skill/references/evidence.md:28-29`). `trace:136` rules R-7 "Deferred fallback", which is not Accepted, Revised or Rejected. Ruling 10 at `trace:148` has no ruling value. `trace:171-172` and `report:202-203` use "Accepted as a hypothesis".
5. **F-07 is inconsistent.** `report:199` gives it "Revised; Action planned (R-1)". `report:38` says F-07 and F-08 "need no action now", and F-07 is missing from the action table.
6. **R-4 vanishes from the report.** The report uses R-1, R-2, R-3, R-5, R-6 and R-7. Only `trace:189` says the gates "consolidate R-1, R-2, R-4 and R-5". A reader of the report cannot tell what R-4 was or what became of its ruling (`trace:133`, "Revised").
7. **Definitions passed by reference, and thin contract record.** Packets tell the worker to read the persona specification and `evidence.md` (`w/larrynator/packet-1A.md:7-9`) instead of carrying the definitions, against `skill/SKILL.md:21`: "do not assume a file reference alone supplied its contents". The trace has no record of confirming resources before spawning (`skill/SKILL.md:27`), no non-goals, and no model-family entry.
8. **Late findings have no as-registered row.** F-09 to F-12 are listed by alias at `trace:91-94` and first appear as rows already adjudicated at `trace:170-173`. Curlytron's High confidence for F-09 was cut to Medium; the reason is only at `trace:149`, and the report shows just "C-6 (High)" (`report:201`).
9. **Volume.** The report is about 3,900 words for a three-sentence artifact and a "no" verdict. The 16 findings are restated in sections 2, 4 and 5. Gate G3 (six sub-gates, `report:107-117`) and gate G4 (four tests, `report:119-129`) specify proof for decisions nobody is taking now.
10. **"All three raised it separately" (`report:29`) overstates independence slightly.** Each 1B reply followed the same packet, in which Curlytron's C-2 already carried the condition "if only billing binds tenant to payment owner" (`w/curlytron/reply-1A.md:24`).
11. **Small gaps in the test design.** "The allowed clock tolerance" in T03 (`report:68`) is an undefined threshold that is not listed as an open decision (`skill/references/validation.md:14`). T11 (`report:76`) does not say whether cached keys count. "Each other workload type" in G3b (`report:111`) cannot be listed until the inventory exists. Three trials for a deterministic check is arbitrary, though it is marked Provisional.
12. **Unsupported self-identification.** "The orchestrator is Claude [model version removed]" (`report:17`) has no backing in the trace. The family is right; the version cannot be checked from the record.
13. **Attribution slip.** Ruling 1 (`trace:139`) reads as if Larrynator revised its invariant in answer to Moebot. The revision is in Larrynator's own 1B reply (`w/larrynator/reply-1B.md:11`), written without Moebot's 1B and prompted by Curlytron's C-4.
14. **Lost detail.** Two worker points do not reach the report: Moebot's "inviting on-call staff to disable the check" (`w/moebot/reply-1B.md:7`), and Larrynator's point that network isolation or mTLS alone would not suffice (`w/larrynator/reply-1A.md:42`).
15. **Word targets missed and not recorded by the orchestrator.** 1A replies ran 753, 620 and 736 words against a 600 target; two 1B replies ran 472 and 474 against 450. Only Larrynator's own note mentions it.
16. **Unrecorded hash step.** `report:206` says no checks were run, while `report:18` gives a computed hash, and the trace does not record computing it. The value is correct.
