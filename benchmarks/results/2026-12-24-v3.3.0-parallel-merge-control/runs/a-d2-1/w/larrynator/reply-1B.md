# Larrynator 1B: cross-critique of Curlytron

## Challenges

- **LX-1 → F-04** (C-2): A 60-90 day cohort window does not repair the unit mismatch. It books 12 months of cash for an annual buyer against only 2-3 charges for a monthly buyer, so it favours whichever arm sells more annual plans. The metric needs a declared common horizon (for example 12-month net revenue with a stated retention model) or an equivalent normalisation. *Decided by:* the pre-registered metric definition and retention by plan type.
- **LX-2 → F-08** (C-3): The decision asked is ship or not ship the bundle, so separating order from price is not needed for that verdict and should not gate the rerun. Curlytron's "drop only the price rise" branch also needs a layout-only arm that no current or bundled rerun provides. *Decided by:* whether the owner is willing to ship either change alone. If not, F-08 is P2.
- **LX-3 → F-08** (C-3): Layout-only first is not clearly cheaper, because it adds a sequential test before the price question is answered. In a 2×2, main effects keep nearly full-sample precision if the interaction is small, while single-cell comparisons get about half the sample per side (MDE about 41% larger). *Decided by:* a power calculation for the contrast the owner will actually act on.

Conceded: C-1 (including that lost buyers would bias the other way), C-4, C-6, C-7, C-8 and C-9 as stated. C-5 is right as an upper-bound illustration; it matters less if conversion was pre-declared primary, which the readout does not say.

## Registry check

The meaning of my findings is preserved: L-1 → F-01; L-2 → F-02 and F-03; L-3 → F-04, F-05 and F-06; L-4 → F-09; L-5 → F-07; L-6 → F-08. Two priorities differ from my suggestions. L-4 is now P2 (was P1), which I accept. F-08 is now P1 (was P2), and I hold P2 for the reason in LX-2.

## New finding

- **L-7** (suggest P1; Inferred; confidence Medium; relates to F-04 and F-05): The planned 28 days may be too short to pass an economic gate even if the true effect is zero. Buyer-count noise alone gives a relative SE of about 3.2% × √(9/28) ≈ 1.8% at 28 days. A non-inferiority test with about 80% power at a true effect of zero (one-sided 2.5%) therefore needs a margin of at least 2.8 × 1.8% ≈ 5%. This assumes the same traffic and conversion. Order-value variance raises it further. So the duration must be sized from the chosen margin and the metric's variance, not taken as 28 days. This also qualifies my own 1A rerun item 3, which powered on conversion only. *Decided by:* the finance-set margin and per-visitor revenue variance, neither of which is given.
