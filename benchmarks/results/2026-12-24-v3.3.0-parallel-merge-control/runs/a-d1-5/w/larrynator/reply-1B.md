# Larrynator: Phase 1B (informed cross-critique)

Basis: Requirements-Reviewed, static only. Nothing executed.

## Challenges to Curlytron

**C-L1. F-02 / P-trigger (CT-2): the claim that one trigger closes the deploy, batch and backfill gaps together does not hold (Inferred, High).**
A trigger can only derive from what the insert carries: nothing states that the batch job writes either metadata key (task.md:12), and a keyless insert, presumably the normal USD case, is either left NULL (gap still open, NOT NULL still blocked) or defaulted to USD (F-01 again). Change: do not credit P-trigger as closing F-02 unless every writer is shown to supply positive currency evidence; explicit writer changes stay the prerequisite.

**C-L2. F-02 / P-trigger: hidden state and ownership (Inferred, Medium).**
During coexistence the app and the trigger would both decide currency, with no stated precedence when column and metadata disagree, no removal condition beyond "batch owner sends it", and a "reject" branch that turns a data-quality problem into refused orders (task.md:7, 9). Against SRP and DRY, my position is not to select it by default; revisit only if a writer cannot be changed, and then with precedence, leave-NULL rather than reject, and a removal gate.

**C-L3. F-03 / CT-1: a view or readiness contract enforces nothing as stated (Inferred, High).**
Finance is said to read `orders.currency` itself as soon as it exists (task.md:13), so a view beside it is bypassed unless Finance changes its query or access to the column is withheld (engine support Unknown). Change: record F-03's control as a named Finance commitment with an owner; also, "Finance keeps its current source" assumes a current source that task.md does not mention.

**Concessions.**
- CT-3 (F-04) is right that USD should go only to rows positively classified as non-pilot. That is stronger than my "no default for unresolved rows".
- CT-2 is right that under A the batch job never fails and keeps receiving USD (F-01). Whether any of those orders are non-USD remains Unknown.
- CT-7 (F-06) is right to keep writing `metadata` until acceptance, as I also proposed.

**My own remedies, corrected.**
- F-03, P-staging (my L-3 fallback): it is costlier than I implied. Exposing `currency` at the end needs a rename or a second copy while writers are live, and writers would have to switch names. Treat it as a last resort, feasibility Unknown; the Finance commitment comes first.
- F-04, my gate G5: matching each row against the mapping is circular, because it checks the backfill against its own rule. It detects execution errors, not a wrong or incomplete mapping. The gate needs a pilot identity source independent of the currency key, or must state that correctness of classification is unverified.

## Registry check

F-01 to F-07 and F-09 to F-12 keep the meaning of my findings. One change requested:
- **F-08** joins two mechanisms with different consequences: replica lag (availability, staleness) and the backfill overwriting a live-written value or not being resumable (data correctness, from CT-10). Suggest splitting the second into **F-08a**, so that a lag-throttle check does not appear to cover it.

## New material finding

**N-L1 (suggest P2; basis Assumed, confidence Low, reachability Unknown).** If any path updates an existing order's currency or `metadata` after that row was filled (old instances during the rollout, task.md:10, or another job), the column becomes non-NULL but stale. A NULL count and a repeat NULL sweep cannot detect it. Check: include update paths in the writer inventory, and run the column/metadata comparison again after the last old writer is gone.

## Direction (unchanged)

B, amended: no default, explicit writer changes including the batch job, positive classification before USD, Finance commitment before the column is added, NOT NULL only after a measured, clean full batch cycle.
