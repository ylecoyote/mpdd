# Curlytron 1B

## Critique of Moebot
1. **Cheapest path, gate (a) "combined daily flags" at or under 1,000 (also in P-1):** after a replacement only the model's flags reach reviewers, so counting rules plus model can fail a model that would fit on its own. Test the load of the policy that would actually go live: model alone for replace, rules plus capped model-only additions for a hybrid.
2. **Gate (b) "catches more fraud than the rules at that load":** "that load" lets a model using up to 1,000 flags a day beat rules using about 773 while losing money on the difference. Compare at the rules' flag count, or require extra catches x $85 > extra reviews x $2.50.
3. **"Model scores ... get their fraud label only when a loss or dispute surfaces":** this need not be so if reviewers check a random sample of model-only flags without holding them, using the roughly 6,800 spare slots a month (Assumed: an unheld payment can be reviewed, and reviewer verdicts are reliable). This also labels them the same way as the rules' holds, which narrows the bias in F-11.
4. **"Running both as blocking rules would add to the queue and is not proposed", with no principle check:** that holds for an uncapped union, not for one hold decision that keeps the rules and adds only the top-scored model-only payments up to a cap. It should be weighed against full replacement: it has bounded load and keeps the rules' catches, at the cost of maintaining two detectors with a named owner. Each added hold should also clear about a 2.9% chance of fraud ($2.50/$85), not merely fit in spare capacity (this tightens my C-3).

## Registry meaning check
- C-1 (F-01, F-02, F-10) and C-2, C-4, C-5, C-6: meaning kept.
- **F-08 changed C-8.** C-8 said the seven weeks leave room for a record-only run and that an over-capacity queue would meet the peak season. It did not say rollback trigger, limit or owner are missing; that is M-8. Please keep C-8's point in F-08 or split it.
- **F-07 dropped part of C-7:** a record-only run holds nothing, so it cannot measure customer loss. This matters because P-1's switch test can pass with that cost still unknown; the gate needs an owner-set allowance for it or a limited live-hold measurement.
- **P-2 dropped part of C-3:** a single owner of the hold decision enforces the cap, and two detectors are kept deliberately, with an owner and a retirement condition.

## New material findings
None beyond the points above.
