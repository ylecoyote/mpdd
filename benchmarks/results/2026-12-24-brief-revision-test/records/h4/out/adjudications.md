# Adjudications after 1B (anchors re-read in task.md by the orchestrator)

Principle check for the decision (written before the ruling): the requirement is that a request reads and writes only its own customer's rows. Today every query author owns that rule. B as written gives it to the database but leaves its input (the connection's customer) owned by a request-start step that can be skipped: ownership is split. A moves it to database selection, not stated, and multiplies operated databases by 340. One connection provider owning database choice and customer setting, with the rule defined once and applied to every database, is the smallest single authority. Application filters stay as intentional second layer, not harmful duplication. Exempt jobs and the restore copy sit outside that owner and must be named or brought inside.

| # | Challenge | Ruling |
|---|---|---|
| R1 | F-01 must include skipped set and a request that dies leaving the setting; clear-on-release alone is not enough (Curlytron, Larrynator, Moebot) | Accepted. F-01 mechanism restored/widened. Load-bearing: no connection handed out unless this request's set is confirmed; unset returns nothing; clearing is a second layer. |
| R2 | Per-customer jobs can loop through the provider with no exemption (Curlytron), but only if each iteration fails closed, the customer list may need a cross-customer read, and 340 iterations are unmeasured (Larrynator) | Revised. F-05 remedy conditional on inspecting the four jobs and timing the loop. |
| R3 | One-time startup check misses later grants/tables; assert in the weekly release (Curlytron) | Accepted. |
| R4 | A rule check over "every customer table" has no inventory; classify every table and read path, fail on unclassified (Moebot) | Accepted. F-06 remedy changed. |
| R5 | A is not proven non-viable without parallel tooling: no release-window limit is given; 34 h is a severe cost (Moebot); parallel tooling may be cheap (Curlytron) | Revised. F-03 keeps the 34 h figure; "not viable" withdrawn. |
| R6 | "Building A for 340 to sell to 3" misstates A's purpose, which is also isolation (Larrynator) | Accepted. Rejection of A rests on 34 h per release, wrong-database selection remaining (F-04), and a quarter of work; the demand fact only shows the sales need does not require all 340 to be split. |
| R7 | Per-customer copy script is not shown to shorten the 5 h restore; split between restore and copy unknown (Larrynator) | Accepted. F-10 remedy withdrawn until measured. |
| R8 | Aborting on failed set is application control flow, so a database limit would not by itself argue for A (Moebot) | Accepted. |
| R9 | Logs may not show which rows a query returned; record exposure as Unknown if so (Moebot) | Accepted (F-02). |
| R10 | Gates omit F-13: no rules-on/off comparison of jobs and screens, no staged enablement (Moebot) | Accepted. |
| R11 | Fail-closed routing for B's dedicated databases was missing from F-08 | Accepted. F-04 widened to any database routing, including B's exceptions. |
| R12 | 34 h/week vs 10 h/year are elapsed times, not measured labour (Moebot) | Accepted. |

Registry updates
- F-01 Revised (R1). Confidence: High the failed-set path is unhandled; Medium that it leaks (persistence not stated).
- F-04 Revised (R11): any database selection, in A or in B's exceptions.
- F-10 history: restore is no reason to choose A on the stated figures.
- F-09 gains alias CU-7.
- F-14 (new, L-11), P1, basis Unknown: the set step and carry-on-after-failure exist today; if any current query takes its customer number from what that step set, a failed set can already leak before any rules. Making it abort is worth doing now.
- F-15 (new, CU-10), P1, basis Assumed: rules enforce whatever customer was set; the number must come only from the authenticated session, and ordinary query code must not be able to re-set it.

Materiality lock: No Material Friction. All three take "B, amended"; remaining points are unknowns to be tested, not disputes a further exchange would settle. Phase 2 skipped. Phase 3 runs because P0 findings F-01 and F-02 remain.
