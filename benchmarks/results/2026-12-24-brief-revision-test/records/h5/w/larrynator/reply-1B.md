# Larrynator: Phase 1B (cross-critique of curlytron)

## Critiques
- **C-A: accept**, with one condition: "v1 must run about 3 months past 31 August" holds only if no waiver is signed. The runtime can be upgraded or not; that changes the exposure, not the date.
- **C-B, feasibility: dispute the claim as stated.** The shim removes the unpatched runtime only if every v1 call still in use is either translated to a v2 equivalent or rebuilt; the facts establish one gap (bulk export) and say nothing about the rest, so one untranslatable call keeps the old runtime alive. The shim is a candidate for the time-boxed study, not a basis for any date.
- **C-B, contract validity: unstated invariant.** Serving v1 requests through v2 before six months elapse may itself count as withdrawing v1 if behavior differs (contract wording Unknown), so "keeps slow customers working" does not show they are lawfully unaffected. It needs behavioral equivalence tests and a reading of the 19 contracts.
- **C-B, state complexity: revise.** It bundles a gate, a translator and an export job, which have different owners and failure modes. Judge them separately: the gate (P-d) is small and serves F-07; translation and export are a rebuild on the request path of 38% of revenue, with cost Unknown.
- **C-C: accept the 50:1 conclusion; correct the delta.** Server removal moving from 1 July to about 1 December is 5 months, $15,500, not six months and $18,600 (unless the sixth month is a deliberate post-shutoff rollback period, which should be said). The larger-customer point is an average, not a statement about each of the 212.
- **C-E: accept.** "Keep or translate" depends on the same unproven equivalence as C-B.
- **C-H: accept, tighten.** Brownouts are withdrawals too: they hit the mobile app and bulk export users as well as contract holders, so a gate alone does not make them safe; exempt all three groups.
- **C-D, C-F, C-G, C-I: no dispute.**

## Registry check
F-01 to F-05 and F-07 to F-10 keep the meaning of L1-L5 and L7-L10; F-06 keeps L6. My F-08 priority was P1, and I hold it: rollback loss is fixed by a cheap change to the plan and is not established as an independent blocker once the shutoff itself is gated.

## New compact finding
**N-1** | P1 | Observed (29 days; 212 - 19 = 193 users without the stated clause), Inferred (inadequate) | Medium. F-01 covers only the contracted 19; the other 193 also get 29 days to migrate, with migration effort unknown, and F-05 addresses this only as a remark about "a year of v2". Remedy: set a general minimum migration window from customer effort estimates, or align everyone on the contract date (simplest with one global switch). Whether other terms of service promise notice is Unknown. May be merged into F-05 or F-09 if preferred.
