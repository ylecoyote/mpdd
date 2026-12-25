# Moebot, Iteration 1B (critique of Larrynator)

I concur with Larrynator's arithmetic (160,000 / 750,000 / $29,800 / $44,800 / $15,000), the verdict, and pre-filtering against all table history. The challenges are to the gates and the debt framing.

## Challenges
1. **G2's "same method without the pre-filter shows duplicates on 1 Sep" holds only if the copy keeps each row's original arrival time and the check is evaluated as of the real load date.** A copy that restamps rows on copying would drop everything and look clean, and a rehearsal run earlier than the load uses a different window; state both as G2 preconditions (the facts do not say how the 5 December copy behaved, and my own 1A item 2 covered the date but not the timestamps).
2. **G1's two totals are necessary but coarse.** Also require 10,000 matched on each of the 91 days (Curlytron's form), so a missing stretch of originals offset by other matches cannot pass unnoticed; if originals have been purged or archived, this gate stops the run instead of loading them again.
3. **G2 allows "at least 1 Sep, 14 Nov, 15 Nov and 30 Nov", but then "1,490,000 rows added" cannot be its pass criterion.** Either rehearse the whole file (preferred; the load is four hours) or give per-day expected counts for the sampled days.
4. **Debt clause: keep the structural alternative as a recorded follow-up, not as an implied requirement of this run.** First principles: this run needs one row per ID, which the full-history pre-filter gives. SRP: the backfill loader owns it. DRY: global replay-safe uniqueness would change the live path's authoritative rule, with index and retention cost that nothing supplied quantifies. So it should not gate release; it needs an owner before the next replay older than 30 days.

## Refinement to my own F-05 (from testing Larrynator's remedy)
With the pre-filter, the inserted IDs are disjoint from the originals, so deleting by the saved list of loaded IDs is safe, and a partly failed load can be resumed by running the filter again. My warning about deleting by ID applies only to the unfiltered load. This supports keeping F-05 at P2.

## New finding
- **moebot-6** (P1, confidence Medium, Assumed): the rehearsal environment may not reproduce arrival times, so a corrected rehearsal can pass vacuously (challenge 1). The control that catches it: the unfiltered run on the same copy must show 750,000 duplicates. Can be folded into F-02 as a distinct mechanism.

## Registry
F-01 to F-05 keep the meaning of moebot-1 to moebot-5. F-02 and F-05 now carry additions from others (step 3 not rehearsed; resuming a partial load); I agree with both.

**Recommendation: HOLD**, unchanged. It becomes RUN when the load is pre-filtered against full history and the pre-load and pre-invoice gates pass. It becomes DROP only if the late usage turns out not to be billable.
