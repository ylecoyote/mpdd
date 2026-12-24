# Phase 3 packet: larrynator (delta-only remediation)

Same contract, read boundaries and rules (skill/agents/larrynator.md, Iteration 3; skill/SKILL.md 'Iteration 3 Triggers and Deliverables'; skill/references/validation.md). Your 1A and 1B are retained in your context; the other 1B critiques, adjudications and lock are below.
Assigned artifact: the unresolved patch delta and state transitions: the crash guard (predicate, error class by index origin) and the export route's states from enabled through contained to re-enabled, with transition conditions. At most three new bullets, about 180 words excluding code and gates. Do not restate converged points. Report any new material finding compactly. If you have nothing to add, say so. Write to w/larrynator/reply-3.md.

## Registry at 1A (changes are listed under adjudication)
```
id | parent_id | originating_round | mechanism | evidence_state | confidence | reachability | priority | status
F-01 (L-1, CU-1, M-3 part) | - | 1A | Upper-bound-only guard lets a negative index pass: wrong element or fault | condition Observed (task.md:5), consequence Assumed (language) / Unreviewed | High logic | Unknown | P1 | Pending / Unresolved
F-02 (L-4, M-3 part) | - | 1A | If index is internally derived, a validation error blames the caller and hides an internal defect | Assumed / Unreviewed | Medium | Unknown | P1 | Pending / Unresolved
F-03 (L-3, CU-3, M-1) | - | 1A | Flag off may not stop the route: cache, restart, flag-source outage default, cohort override, UI-only gating, queued export work | Assumed / Unreviewed | Medium | Unknown | P1 (gate) | Pending / Unresolved
F-04 (L-2, CU-2, M-2 part) | - | 1A | Vulnerable parser may be reachable through entry points the flag does not gate | Inferred (Curlytron: Assumed; Moebot: Assumed) / Unreviewed | Medium | Unknown | P1 (gate) | Pending / Unresolved
F-05 (L-5, CU-4, M-2 part) | - | 1A | Disabling does not reveal or remedy exploitation before the disable; logs may rotate | Inferred gap (Curlytron: Assumed; Moebot: Assumed) / Unreviewed | Medium | Unknown | P1 | Pending / Unresolved
F-06 (L-6, CU-5, M-5) | - | 1A | No owner or re-enable condition: route may be turned on before the fix is verified | Inferred (Moebot: Assumed) / Unreviewed | Medium | Unknown | P1 | Pending / Unresolved
F-07 (M-3 part) | - | 1A | Guard placed after side effects leaves partial work; shared mutable items allows check/access race | Assumed / Unreviewed | Low | Unknown | P2 | Pending / Unresolved
F-08 (M-4) | - | 1A | Same unchecked index pattern at sibling call sites | Assumed / Unreviewed | Low | Unknown | P2 | Pending / Unresolved
F-09 (M-6) | - | 1A | Beta users and clients lose workflow or retry against disabled route | Assumed / Unreviewed | Low | Unknown | P2 | Pending / Unresolved
```

## Adjudication (task.md:5-6 re-read)
Principle check applicability: the local guard and the existing-flag disable are debt-neutral; no separate assessment.
Fallback proposals that add a rule outside the endpoint (deny the input at the shared parser; gateway block): requirement = no path reaches the flaw; owner = the parser for an input rule, the gateway for a route block; one parser rule avoids per-route copies (DRY) but changes parser behaviour. Both are temporary containment: keep the structural fix as the obligation, name an owner, remove the temporary rule once the fix passes the re-enable gate. Selected only as conditional fallbacks.

A-1 Lower bound as separate P0 (Larrynator vs CU-1): Accepted challenge. F-01 stays P1; `0 <= index` is an acceptance condition of the P0 crash patch unless the type excludes negatives.
A-2 Static one-repo caller search is too weak (Larrynator): Accepted. F-04 search covers services/packages shipping the parser, dynamic dispatch, older running deployments.
A-3 Rejection alone does not show non-invocation (Larrynator, Moebot): Accepted. Parser-side signal, with a non-production flag-on control showing it can fire.
A-4 One-instance benign request is insufficient (Moebot): Accepted. Evidence per serving instance.
A-5 Restart and flag-outage checks split from the immediate probe (Curlytron): Revised. Per-instance probe gates "contained now"; restart/outage behaviour comes from configuration or a non-production drill and gates "containment durable". No production outage.
A-6 Single-input regression can pass a non-structural patch (Larrynator): Accepted. Re-enable tests the failure class and every entry point.
A-7 Index origin must be checked inside the patch, not after (Larrynator): Accepted.
A-8 No new counter in hotfix (Curlytron vs M-3): Revised. Use the existing internal-error and logging path, which must reach alerting; no new counter required.
A-9 Lock vs snapshot (Curlytron): Accepted, only if items is shared; guard and access use one consistent copy.
A-10 M-1/M-2 as P0 (Curlytron): Accepted. F-03, F-04 stay P1 and hold any "contained" declaration, not the flag flip. Moebot concurs.
A-11 Fallback needed if flag fails (Moebot): Accepted. Gateway block or route removal.
A-12 F-04 basis "Inferred" too strong (Moebot): Accepted. Basis Assumed.
A-13 F-06 priority (Moebot): Accepted. P1; Larrynator does not contest.
A-14 Sibling search and accessor (Curlytron): Accepted. Search does not hold the patch.
A-15 No new unavailable response (Curlytron): Accepted. Existing flag-off response; messaging separate.
Registry changes: F-01 consequence basis Inferred conditional on Assumed language (len() does not identify the language); F-02 gains alias "upstream off-by-one masked"; F-07 split into F-07a (side effects before guard) and F-07b (check/access race, cross-ref F-02), F-07 retained as parent; F-04 entry points include aliases, versioned routes, internal callers; F-10 (CU-6) registered: previously produced export files or links remain retrievable if the flaw affects output contents or access, 1B, Assumed, Low, Unknown, P2.

## Materiality lock
No Material Friction: every decisive challenge is resolved above; zero issues locked; Iteration 2 skipped. Iteration 3 is triggered because both stated P0 flaws remain unremediated. No 1C (Shempomatic inactive).

## Full 1B reply: larrynator

# Larrynator 1B: critique of Curlytron

## Material challenges
- **CU-1 (F-01):** The two-sided predicate is right, but a separate P0 for the lower bound is not established while negative-index reachability is Unknown. Treat `0 <= index` as an acceptance condition of the P0 crash fix (F-01 can stay P1), and note that `len(items)` does not identify Python, since Go also uses it (Assumed either way).
- **CU-2 (F-04):** "List every caller; if the beta route is the only one, reject" is too weak a falsifier if it is only a static search of one repository. It must also cover other services or packages shipping the same parser, dynamic dispatch, and still-running older deployments (Assumed).
- **CU-3 (F-03):** A rejected benign request does not by itself show the parser was not invoked, because the rejection could come after parsing. The check needs parser-side evidence, such as a trace or invocation counter, with a flag-on control in a non-production environment showing that the signal can fire.
- **CU-5 (F-06):** A regression test that reproduces one vulnerable input can pass after a patch that only blocks that input, while the promised fix is structural. The re-enable gate should also test the failure class with variants or parser fuzzing, plus a check that F-04's other entry points use the fixed parser.
- **Next action 1 (F-02):** Checking the index's origin after shipping risks releasing the wrong error class. It is a cheap lookup that decides what the guard returns, so do it as part of the patch without delaying the crash fix for any redesign.

No challenge to CU-4, or to CU-2's "disable now, do not wait for the caller search".

## Registry meaning check (L-1 to L-6)
Meaning is preserved, with these differences:
- **F-02 / F-07:** L-4 named concurrent mutation between check and access as one internal cause. F-02 omits it and F-07 carries the race. Acceptable if the two stay cross-referenced.
- **F-03 / F-05:** L-5's "cancel in-flight and queued export work" now sits in F-03. Acceptable, since F-05 is then only about past exploitation.
- **F-06:** I suggested P2 and the registry has P1. I do not contest P1, because premature re-enable reopens the vulnerability.

## New material findings
None.


## Full 1B reply: curlytron

# Curlytron: Phase 1B (critique of Moebot)

## Challenges
1. **M-1/M-2 "suggest P0" (F-03, F-04):** both rest on Assumed gaps, so keep them P1 with a gate that holds the "contained" claim. A P0 label would treat a hypothesis as an established blocker.
2. **M-1 verification on every instance, restart and flag-source outage:** split it by what it decides: a direct request per deployed environment gates "contained now", while restart and outage behaviour can follow immediately from flag configuration or a non-production drill. Do not induce a flag-service outage in production to prove the default.
3. **M-2 caller enumeration (F-04):** if there are several callers, denying the vulnerable input at the shared parser may close them all in one place, instead of one containment per route. It changes parser behaviour and needs its own tests, so it is a fallback and must not delay the flag flip.
4. **M-3 "internal error with a counter" (F-02):** the essential point is not to report an internal defect as a caller's validation error; the existing internal-error and logging path is enough, and a new counter should not be part of the hotfix.
5. **M-3 "same lock or same snapshot" (F-07):** nothing shows that `items` is shared. If it is, prefer reading from one local immutable snapshot (a real copy where the container is mutable, not just a second reference) over adding a lock.
6. **M-4 (F-08):** "search before closing the crash class" is right only if it does not hold the one-line P0 patch. Do not introduce a shared accessor unless the search finds real duplicates.
7. **M-6 (F-09):** adding an explicit unavailable response to the disabled route may require new code and a deploy. Use whatever the existing flag-off path returns for containment, and handle messaging separately.

## Registry check on my findings
- **F-01, F-03, F-04, F-05, F-06:** meaning kept.
- **F-01:** I labelled the negative-index consequence Inferred, conditional on an Assumed language; the registry records only "Assumed (language)". I accept P1 as a standalone finding, provided the lower bound ships inside the P0 crash patch.
- **F-02:** my next action 1 also raised tracing an upstream off-by-one that a validation error would mask. Add that alias if provenance is tracked at that level.

## New compact finding
- **CU-6 (suggest P2; Assumed; confidence Low; reachability Unknown):** if the export route produces stored files or download links, flag-off may leave earlier outputs retrievable through a separate path (task.md:6). This matters only if the vulnerability affects output contents or access; check which before acting.


## Full 1B reply: moebot

# Moebot: Iteration 1B (critique of Larrynator)

I agree with Larrynator's direction on both responses. The challenges below are about whether the proposed proof and ranking would hold up in production.

## Challenges

1. **L-3 (F-03): the verification can pass while the route is still live.** A benign request "in each deployed environment" reaches one instance behind a load balancer, so stale or unrestarted instances go untested; require evidence per serving instance (flag state or a direct probe), plus evidence that the parser was not invoked, since a rejection response alone does not show that.
2. **L-3 (F-03): no fallback if the flag fails the check.** The vulnerability then stays exposed while someone improvises, so name the next step now: block at the gateway or remove the route.
3. **L-2 (F-04): the basis "Inferred" is too strong.** Line 6 naming a "structural parser fix" gives no evidence of a second caller, so this is Assumed, as Curlytron and I labeled it; the gate to enumerate callers stands either way.
4. **L-6 (F-06): P2 is too low.** Turning the flag back on before the fix is verified reopens a stated P0 vulnerability with a single toggle, so I support the registry's P1.

No material challenge to L-1, L-4 or L-5.

## Registry check of my findings
- **F-01, F-02 (M-3 parts):** meaning kept. The F-02 remedy should keep the internal error plus log or counter, so the defect stays visible to alerting.
- **F-03 (M-1), F-04 (M-2 part):** meaning kept, reading F-04's "entry points the flag does not gate" as including aliases, versioned routes and internal callers from M-1.
- **F-05 (M-2 part), F-06 (M-5), F-08 (M-4), F-09 (M-6):** meaning kept.
- **F-07 (M-3 part):** meaning kept, but it joins two separate mechanisms (partial side effects; check/access race) with different checks. I suggest recording them as F-07a and F-07b.
- **Priority changes:** I suggested P0 for M-1, M-2 and M-3 and P1 for M-4; the registry shows P1 and P2. I accept P1 for F-01, F-03 and F-04 on the evidence rules, since no gap is established, provided the F-03 and F-04 gates block any "contained" declaration (not the flag flip itself). I accept P2 for F-08.

## New material findings
None.

