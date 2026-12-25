# Finding registry (as registered after 1A; all adjudication Pending, disposition Unresolved)

| id | parent | round | mechanism | evidence_state (basis / support) | confidence | reachability | priority | status |
|---|---|---|---|---|---|---|---|---|
| F-01 (CU-1, L-1, M-1) | - | 1A | Customer set step fails on a reused connection, request continues; row rules then serve the previous customer's rows | Inferred (facts Observed) / Unreviewed | High that path is unhandled; Medium that it leaks | Unknown (does the setting persist?) | P0 | Pending |
| F-02 (CU-4, L-3, M-4) | - | 1A | Two more live queries lack the filter now; past exposure unknown; there may be others | Observed / Unreviewed | High | Unknown | P0 | Pending |
| F-03 (CU-3, L-2, M-3) | - | 1A | Proposal A: 340 x 6 min one at a time = 34 h per weekly schema change; mixed versions, partial failure | Inferred from Observed / Unreviewed | High | Applies under current tool | P1 | Pending |
| F-04 (L-4, M-3, CU-3) | - | 1A | A keeps the same failure in routing form: wrong or failed database selection reads another customer's database | Assumed (routing not stated) / Unreviewed | Medium | Unknown | P1 | Pending |
| F-05 (CU-2, L-5, M-2) | - | 1A | Exempt account for four nightly jobs is a standing bypass; if request code can obtain it, B is off; jobs unprotected by rules | Inferred / Unreviewed | High | Unknown | P1 | Pending |
| F-06 (CU-5, L-6, M-2) | - | 1A | Weekly schema changes can add a table with no rule | Assumed / Unreviewed | Medium | Unknown | P1 | Pending |
| F-07 (CU-6, L-6, M-2) | - | 1A | Not stated whether rules restrict writes, or whether the application's account is subject to them | Assumed/Unknown / Unreviewed | - | Unknown | P1 | Pending |
| F-08 (CU-7, L-7, M-6, M-7) | - | 1A | B's dedicated databases need routing, job fan-out, release, restore work; no estimate or owner against 4-month, $480k/yr window; meaning of "separate database" unconfirmed; each adds 6 min per release | Observed gap / Unreviewed | High | Applies | P1 | Pending |
| F-09 (L-8, M-5) | - | 1A | A takes a quarter: about one month slack on the sales window; isolation gap stays open meanwhile | Inferred / Unreviewed | Medium | Applies | P1 | Pending |
| F-10 (CU-8, L-9, M-8) | - | 1A | B leaves single-customer restore at ~5 h (twice last year); copy-back under rules/exempt account could write wrong customer's rows | Observed duration; copy risk Assumed / Unreviewed | Medium | Unknown | P2 | Pending |
| F-11 (CU-9, L-10, M-9) | - | 1A | +4% p95 measured on a copy; no latency limit; large-customer load unmeasured | Observed / Unreviewed | High | Unknown | P2 | Pending |
| F-12 (M-10) | - | 1A | Caches, files, exports, search indexes not covered by either proposal; existence not stated | Assumed / Unreviewed | Low | Unknown | P2 | Pending |
| F-13 (orchestrator) | - | 1A registration | Turning rules on makes a path that lacks a customer setting return fewer or no rows rather than an error (the task states rows are hidden): a job or screen not found by the trial could produce wrong output silently; no staged enable/disable step is proposed | Hidden rows Observed; silent wrong output Inferred / Unreviewed | Medium | Unknown | P1 | Pending |
