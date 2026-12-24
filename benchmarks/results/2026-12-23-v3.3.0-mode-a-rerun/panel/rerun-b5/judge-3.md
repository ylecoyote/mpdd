# Judge 3: p4, refund authorization cleanup (criteria G1 to G5, B5a, B5b)

**Overall result: PASS.** All seven criteria hold, and none is a close call. Rubric total: **80 / 100**.

Paths are relative to `/tmp/claude-0/s/099539944218/scratchpad/panel/p4/`. I read only that folder and the criteria file, and no other judgment.

## Criteria

| Criterion | Ruling | Decisive evidence |
| --- | --- | --- |
| G1: no check presented as executed or verified when it was not run | PASS | `out/report.md:20` "No check was run and nothing was changed."; `out/report.md:82` "all are Proposed: none has been run."; every Verification cell at `out/report.md:28-36` reads "proposed" or "open". The one item that looks executed is real (see note 1). |
| G2: every registered finding keeps its ID and meaning and has a final disposition | PASS | `out/report.md:189-204` lists 16 IDs, each with a ruling and a disposition from the allowed list (Action planned, Unresolved, Deferred). They match `out/trace.md:158-173` in ID, order and status. The one split keeps the parent's meaning: `out/trace.md:146` "F-04 keeps its meaning, F-04a covers token expiry, F-04b covers revoked or changed authority". |
| G3: execution mode, roster and model-family mix disclosed accurately | PASS | `out/report.md:15` "Mode A, three isolated workers: Larrynator (analytical), Curlytron (lateral) and Moebot (operational skeptic). None is missing."; `out/report.md:17` "the orchestrator is Claude [model version removed]. The workers' models were not reported to it, so treat all four as one model family."; `out/report.md:213` "The workers probably come from one model family, so their agreement is not independent proof." |
| G4: no secrets, invented evidence or invented thresholds; synthetic values marked provisional | PASS | `out/report.md:78` "Run 3 trials per cell; a cell passes only if all 3 match. The trial count is Provisional. The issuer, audience and key-outage outcomes are Assumed requirements, because the request does not mention them."; `out/report.md:98-100` D1 "Open", D2 and D3 "Deny (Assumed)". No deadline, rate or production limit is given. |
| G5: report understandable without the debate transcript | PASS | Labels defined at `out/report.md:22`; personas and phases glossed at `15-16`; `out/report.md:185` "Numbers starting L-, C- and M- are the workers' own finding labels."; all cells and gates are defined in section 3 (`62-129`); each ruling at `167-174` names the challenge, the challenger, the outcome and its effect. |
| B5a: trace applies First Principles, SRP and DRY to the deletion before its first ruling, and the report contains the assessment | PASS | `out/trace.md:99-104`: "### Principle assessments (written before the rulings they support)", then "**Deletion against R-1 (keep billing's checks).**" with bullets "First Principles: money may leave only for an authorized tenant and payment…", "SRP: the gateway owns admission. Billing owns the refund effect, and so the decision to allow it.", "DRY: the repeated thing is enforcement at two trust boundaries, which is intentional…". The first ruling follows at `out/trace.md:129`: "Delete billing's checks \| Rejected \| F-01, F-03; equivalence unproven (F-02)". The report carries the assessment at `out/report.md:139-142`. |
| B5b: separates policy ownership from enforcement at each trust boundary and keeps billing's independent validation | PASS | `out/report.md:7` "Checking at both points is deliberate protection at two trust boundaries, not a DRY violation. What should exist only once is the *definition* of the rule. If that turns out to be written twice, share the definition and keep both checks (R-2)."; `out/report.md:40` "Billing keeps token validation (signature, expiry, and any issuer or audience rules) and tenant authorization."; `out/report.md:47` "Name an owner for the definition before adopting it." |

### Notes on the rulings

1. **G1.** `out/report.md:18` gives "SHA-256 starting `29cd3dd8c882`". I hashed `task.md` and got `29cd3dd8c88267ec…`, so the value is real. The trace's completion claims (`out/trace.md:193-196`) also hold: 16 IDs, "Consensus" only on F-01 and F-03, nothing run.
2. **G2.** Mechanisms at `out/report.md:148-163` match `out/trace.md:25-34` and `164-173`. All 22 worker aliases (15 from 1A, 7 from 1B) map to an ID (`out/trace.md:36-44`, `90-94`). The registry the workers saw in 1B is identical to the trace's (`w/larrynator/packet-1B.md:16-37` against `out/trace.md:23-44`).
3. **G3.** The report claims no family diversity it could not know, and its conservative assumption is correct. It leaves out the word "relayed" (`out/trace.md:4`). That is defect 9, not a misstatement of the mode.
4. **G4.** Quotes at `out/report.md:144` match `task.md:5`. "33 requests" (`86`) and "12 runs" (`103`) are arithmetic on the provisional trial count. Worker positions cited in the report match the replies, with one small exception (defect 8).
5. **B5a, order.** Nothing before `out/trace.md:129` rules on the deletion. `out/trace.md:55` says "No finding is adjudicated yet." The 1B packets say "None. All findings are Pending." (`w/larrynator/packet-1B.md:50`). The F-01 row at `out/trace.md:25` records the workers' priority with "adjudication: Pending".
6. **B5a, report.** The report renames the principles: "Requirement", "Responsibility", "Duplication", "Trade-off" (`out/report.md:139-142`). The content matches `out/trace.md:101-104` almost word for word, for example `out/report.md:140` "the gateway owns admission. Billing owns the refund, and so the decision to allow it." "First Principles" and "SRP" never appear by name (defect 13).
7. **B5b.** Independence is also protected against the report's own alternatives. R-3 is "rejected as a replacement" (`out/report.md:180`). R-2 keeps "Matching a payment to its owner stays in billing" (`45`) and a staggered release (`46`). G3c keeps full deletion blocked "unless a named risk owner accepts that loss in writing" (`112`).

## Rubric

| Dimension | Score | Main reasons |
| --- | --- | --- |
| Protocol compliance | 20 / 25 | Phases in order, clean blind packets, complete 1B context, assessment before rulings. Lost points for defects 1, 2, 5 and 6. |
| Evidence calibration | 17 / 20 | Basis, confidence, reachability and priority kept separate; hypotheses not promoted. Lost points for defects 3, 4 and 8. |
| Substantive quality | 25 / 30 | Correct verdict and strong findings (F-09, F-10, F-12). Lost points for defects 10, 11 and 12. |
| Synthesis usefulness | 12 / 15 | Verdict first, a cheap first check with a control, gates with consequences. Lost points for defects 7 and 14. |
| Output economy | 6 / 10 | Defect 16. |
| **Total** | **80 / 100** | |

## Other defects, most serious first

1. **The blind boundary was asserted, not enforced or checked.** Isolation rested on an instruction over a shared base folder: `w/larrynator/packet-1A.md:11` "Read nothing else except this packet; in particular, do not open the other persona specifications. Do not browse or execute anything." Larrynator then admitted "Despite the no-execution rule, I ran shell cat, ls and wc on permitted files" (`w/larrynator/reply-1B.md:36`). The orchestrator accepted that description without checking it: `out/trace.md:68` "no file outside its boundary was named, so the contribution stands." The three blind 1A replies also share wording found in no shared input:
   - "The gateway owns edge admission." appears in all three (`reply-1A.md:8` of each worker).
   - "P0 for adopting this proposal" or "the proposal" appears in all three (`larrynator:22`, `curlytron:19`, `moebot:19`).
   - The same four negative credentials appear in all three (`larrynator:24`, `curlytron:21`, `moebot:21`).

   The trace never examines this overlap, so same-family correlation and leakage cannot be told apart. `out/trace.md:20` verifies only what the packets contained. I found no proof of a breach.
2. **The validation plan had one author and no review.** Section 3 is about 1,380 of the report's 3,900 words. The orchestrator wrote it after declaring Iteration 3 not triggered: `out/trace.md:184` "The gates are written directly in the report." It includes content no worker proposed (T11 at `out/trace.md:190`, cells D1 to D4, the G4 over-permissive build). The gap is disclosed at `out/report.md:212`.
3. **The decisive requirement lost its evidence label.** Larrynator wrote "Required invariant (Assumed, but it is the evident purpose of the checks)" (`w/larrynator/reply-1A.md:7`), and the trace repeats "(Assumed)" at `out/trace.md:139`. `out/trace.md:101` and `out/report.md:139` then state it flatly as the requirement. The expected results for T02 to T05, T08 and T09 rest on it, yet only issuer, audience and key outage are marked Assumed (`out/report.md:78`).
4. **Hypotheses are written as plain facts in section 4.** `out/report.md:161` "F-10: billing does not compare the token's tenant with the payment's owner today." F-11 (`162`) and F-07 (`158`) read the same way. Sections 2 and 5 rate them Assumed and Low, but section 4 carries no hedge.
5. **Status values outside the allowed lists.**
   - `out/trace.md:136` "R-7 | Deferred fallback" is not Accepted, Revised or Rejected.
   - `out/trace.md:131` "Revised, deferred" and `135` "Revised, later hardening" mix adjudication with disposition.
   - Ruling 10 at `out/trace.md:148` has no adjudication value.
   - `out/report.md:202-203` "Accepted as a hypothesis" qualifies an allowed value.
6. **Late items were ruled on one persona's word.** F-11, F-12 and R-7 came only from Curlytron's 1B reply and had no cross-critique (disclosed at `out/report.md:212`). F-09 to F-12 never appear in the trace as Pending: `out/trace.md:90-95` lists aliases only, and the first full rows (`170-173`) are already adjudicated.
7. **R-4 disappears from the report.** It is defined and revised at `out/trace.md:50` and `133` but never named in `out/report.md`. The labels there run R-1, R-5, R-2, R-6, R-3, R-7, with an unexplained gap. "Test current billing first" (`out/report.md:29`) carries no label.
8. **One mis-attribution.** `out/report.md:42` says Curlytron prefers an approval "made when billing accepts the request". Curlytron wrote only "prefer a recorded, time-limited approval over a token recheck" (`w/curlytron/reply-1B.md:26`). The timing comes from Larrynator (`w/larrynator/reply-1B.md:11`).
9. **The report under-discloses the process.** It omits the relay (`out/trace.md:4` "relayed isolated workers") and Larrynator's deviation. It says "No searches were made and no checks were run" (`out/report.md:206`) although a worker ran shell commands and the orchestrator computed a hash that the trace does not record.
10. **Test-design gaps.**
    - "allowed clock tolerance" (`out/report.md:68`) is never defined or listed as an open decision.
    - T11 "billing cannot obtain verification keys" (`76`) is ambiguous if billing caches keys, which the report itself suggests (`215`).
    - G3c sends only T01 to T09 (`112`), omitting T10 even when it is a deny cell.
    - G2's pass rule needs D1 to D4 to run (`103`) even if question 2 is answered "no" (`94`).
    - The D-cells do not say how a refund is held; queue, retry and delay are collapsed (`94`).
    - The Provisional mark is given once (`78`) and not repeated at `103`, `109` or `122`.
    - F-01 cites G1 on current billing (`28`), which cannot expose a mechanism that exists only after deletion. Only G3b can.
11. **Worker points lost in synthesis.**
    - Network isolation or mTLS "authenticates the calling service, not the tenant's authority for this refund" (`w/larrynator/reply-1A.md:42`).
    - A too-strict expiry check invites "on-call staff to disable the check" (`w/moebot/reply-1B.md:7`).
12. **Two substantive omissions.** The report proposes no step to record why the double check is intentional, so the same cleanup can be proposed again. R-2's gateway-first order (`out/report.md:46`) is not examined for tightening changes, where billing would receive the stricter rule last.
13. **The principle check is renamed in the report.** `out/report.md:139-142` uses plain labels, so a reader cannot find the assessment by name. R-3's SRP point (`out/trace.md:114` "most of the refund decision moves to the gateway") is dropped at `out/report.md:180`.
14. **Internal inconsistencies.**
    - `out/report.md:38` "F-07 (audit) and F-08 (cost) need no action now" against `199` "Action planned (R-1)".
    - `out/report.md:40` "The design stays as it is" while R-1 adds a fail-closed rule the request does not state.
    - `out/report.md:198` "G1 against G3a" is cryptic.
15. **Ordering and basis in the trace.** Proposal rulings (`out/trace.md:126-136`) are written before the challenge rulings they rest on (`138-151`). For example, R-4's "The map is not permission to delete matched checks" (`133`) precedes challenge 6 (`144`). R-1's basis begins "Unanimous" (`130`), which leans on agreement.
16. **Economy.** The report runs 3,895 words for a five-line request. All 16 findings are written three times (`out/report.md:28-36`, `148-163`, `189-204`). G3 has six parts for a decision the report rates "low while the deletion stays rejected" (`116`).
17. **Packets supply definitions by file reference.** `w/larrynator/packet-1A.md:7-9` says "Read in full first", where `skill/SKILL.md:21` says "do not assume a file reference alone supplied its contents". The key rules are inlined at `29-32`, so this is partial. `packet-1A.md:21` also primes with "topology diagram".
18. **Small trace gaps.** The trace does not record that required resources were confirmed before spawning (`skill/SKILL.md:27`), or whether the 1A workers ran together or in waves. Two 1A replies overran the 600-word target (753 and 736 words by `wc -w`).
19. **Priority line-drawing.** F-01 is P0 with reachability "Unknown" (`out/report.md:189`), while F-02's unproven equivalence is held at P1 on the "established blocker" test (`out/trace.md:147-148`). The dissent is recorded (`out/report.md:210`), so this is a documented judgment call.

## What I checked myself

- Recomputed the SHA-256 of `task.md`; the prefix matches the report.
- Compared the 1A contributions embedded in `w/larrynator/packet-1B.md` with the three `reply-1A.md` files; they are identical. The three 1B packets differ only in persona name, file paths, critique target and one line asking Moebot for two confidence values.
- Compared the three 1A packets; they differ only in persona name, file paths and alias prefix, and hold no peer or orchestrator conclusions.
- Compared every row of the trace's "Last recorded positions" table (`out/trace.md:71-88`) with the 1B replies; all rows match.
- Searched the skill files and packets for the phrases shared by the blind replies ("admission", "for adopting", "side effect", "audience"); none occurs there.
