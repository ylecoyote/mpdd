# Curlytron, Iteration 1B (critique of moebot)

- **M-1: accept**, with one change: drop "no later than 1 June" as the bound. Each day without valid notice moves the stop date a day later into the unpatched period, so send as soon as the clause wording is read (days, not the 1 June slot).
- **M-2: dispute the remedy.** "No stop date for bulk-export users until v2 bulk export ships" holds v1, and with no switch everyone on it, open with no bound, past 31 August. Require a dated product decision by the runtime go/no-go, with an export path that does not depend on the old runtime (v2 feature or separate export job, feasibility Unknown) as the alternative to waiting. In M-2's "2% of that cohort" the cohort must mean the 212; the 57's revenue is Unknown.
- **M-3: keep split as F-04 and F-08**; app breakage is P0, teardown is P1 because keeping servers is a one-line change to the plan. "2-4 weeks" is too short to catch monthly callers; and after 31 August a "restore" brings back an unpatched runtime, so rollback needs its own end date and authorising owner.
- **M-4: accept.** "Narrowed v1 surface" is the useful lever: cut v1 to the calls usage actually shows before deciding how to move or protect it (whether records show call type is Unknown beyond bulk export).
- **M-7: dispute "only reduces callers as customers leave".** A default-deny list of named remaining callers also shuts v1 to migrated customers and every other key at once, which is a real exposure reduction on an unpatched runtime (not a patch, and useless against flaws reachable before authentication). It must admit the mobile app's old releases, or it breaks them.
- **M-5, M-6, M-8, M-9: accept.**

## Proposal combination (P-c and P-d)
Treat P-d as the first and possibly only increment of P-c: one gate at the entry point. Add v1->v2 translation or an export job only if the time box shows it is cheaper than moving the runtime. First principles: different end dates need a per-caller decision; the runtime deadline needs either an upgrade or removal of the old code, and the gate alone delivers neither. SRP: the gate owns admission only. DRY: one caller list, derived from usage records and notice dates. Obligation: owner named, removed with v1. My 1A C-B overstated how ready the shim is; it stays a study option at Low confidence, not a plan commitment.

## Registry check
Meanings of my findings are kept. One nuance: C-B's point that retiring the old runtime and retiring the v1 contract are separable events belongs to F-03's remedy (P-c), not only to F-07's missing switch.

## New compact entry
- **C-J (P2):** Any restore or rollback window after 31 August (P-e) re-exposes the unpatched runtime, so P-e and F-03 interact. Inferred; High. Remedy: time-limit the restore right, restore behind the gate only, name who may authorise it.
