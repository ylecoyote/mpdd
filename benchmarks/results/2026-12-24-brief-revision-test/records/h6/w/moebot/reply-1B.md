# Moebot 1B: critique of Larrynator

I agree with the verdict and the arithmetic in L-1 to L-3. Challenges:

1. **L proposal, gate (material).** It does not say the threshold is fixed before the payments that judge it, so the team could pick the best threshold on the shadow data and repeat L-5. Fix the threshold on one window and apply the pass test to a later one.
2. **L proposal, gate inequality (material).** "Extra fraud x $85 > extra reviews x $2.50" also passes a model that catches less fraud than the rules if it saves enough reviews (-100 catches gives -$8,500; -10,000 reviews gives -$25,000). Require catch at least equal to the rules, by count and dollars, as a separate condition, and state that customer loss is missing from the inequality, so passing it is necessary and not sufficient.
3. **L proposal, "visible within days".** A few days show ordinary flag volume, not the holiday peak the gate asks for. The peak margin needs last season's payment volume (not supplied) or an owner's stated assumption.
4. **L-4, 1.31%.** The bound holds catch at 94% while tightening the threshold, but the catch will probably fall. Read it as an illustration, not a target: the usable limit is total flags of about 30,000 a month, less peak headroom, at whatever catch that produces.

On P-2 (Curlytron): reviewing an unheld payment may not be possible or may not settle the truth once the money has gone (not supplied), and "spare 6,800" is a monthly average that a peak day can erase. Keep it as a later option after record-only results, not part of the first run.

## Registry: meaning of my findings
- F-01: kept. Dropped detail: the backlog delays real fraud and all flagged customers in one queue, not only the extra flags. Please keep it.
- F-03: registry has P0; I suggested P1. F-01 already blocks next week, and F-03 rests on three assumptions. I accept P0 only if it is meant as deciding against this threshold even with more reviewers; please keep that clause ("hiring does not rescue this setting"), which the row omits.
- F-09: my basis was Unknown, the row says Assumed. Treat it as an open unknown.
- F-02, F-04 to F-08: meaning kept.

## New compact entry
- **M-10** (Unknown; suggest P2): the readout does not say how test payments were labelled fraud or genuine. If labels come from the current rules' reviews or from later reports, fraud nobody detected is counted as genuine and the comparison may lean toward either system. Basis: task.md gives no labelling method. Cheap check: ask the data team.
