# Larrynator 1B: critique of Curlytron, registry check

## Challenges
- **CU-2 (refine, do not reject).** The per-customer loop is a sound way to shrink the bypass, but it removes it only if the loop sets and confirms the customer through the fail-closed provider each iteration and stops that customer's work on failure; the customer list itself may also need a cross-customer read, and 340 iterations inside the nightly window is unmeasured. SRP favours one connection provider for requests and jobs; First Principles keeps the exemption only for true aggregates, which the facts do not identify.
- **CU-3 (arithmetic upheld; one argument should not carry weight).** "Building A for 340 to sell to 3" misstates A's purpose: the task offers A to prevent cross-customer exposure, not only to win sales. The rejection should rest on the 34 h release under the current tool and on A not removing wrong-context selection (F-04), and stays conditional on the tool not being parallelised.
- **CU-8 (remedy unsupported).** A scripted per-customer copy speeds only the copy step; the stated method first restores the whole database to a spare server, and how the 5 h splits between the two is not given. "Far cheaper than A" may hold, but no claim that it shortens restore materially does until the split is measured.
- **CU-1 (upheld, one bound).** High confidence "if the setting survives reuse" is right as a conditional; whether it survives is Unknown, so the gate must test persistence itself as well as injected set failure. Clearing on return without the abort is not sufficient as a sole fix, so (1) and (3) should be mandatory and (2) treated as a second layer.
- **CU-7 (upheld).** "Same schema and rules on dedicated databases" is the DRY-correct choice (one rule definition, one code path); it should be a condition of B, not a side remark, and the rule-coverage release check (F-06) has to run against every database.

## Registry check (my findings)
- F-01: I rated the leak consequence High; I accept "Medium that it leaks", because persistence of the setting is not stated.
- F-10: my L-9 also said restore is **no reason to choose A** (10 h a year against 34 h per week, A's restore duration unstated). The registered mechanism drops that comparison; please keep it in the history.
- F-02, F-03, F-04, F-05, F-06, F-07, F-08, F-09, F-11: meaning kept.
- F-13 (not mine): plausible; a setup failure should surface as an error rather than an empty result, which the abort in F-01 covers for requests. It does not cover jobs, so compare each of the four jobs' outputs with rules on and off on the copy.

## New compact finding
- **L-11 (P1, basis Unknown).** The set step and its carry-on-after-failure exist today, before any row rules. If any current query takes its customer number from what that step set (not stated), a failed set on a reused connection can already filter for the previous customer. Find out where filters get the number; making the step abort on failure is worth doing now, whichever proposal is chosen. No architectural debt: it is the first piece of the F-01 fix.
