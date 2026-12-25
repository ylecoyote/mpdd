# Moebot 1A: independent contribution (Strategy mode, task.md only)

## Recommendation
**Release the four-field form as tested.** Both parts of the pre-agreed rule (task.md:7) pass, and none of the three objections shows a harm inside that rule. No release blocker (P0) found. Depends on: the released form is the tested one, and the order page still collects phone and address when missing (task.md:23).

## Arithmetic (from task.md:18, :20, :21)
- Completion: 9,018/20,040 = 45.0%; 10,778/19,960 = 54.0%; +9.0 points (rule: >= +5). Approx. 95% interval +8.0 to +10.0 (normal approximation, mine).
- First orders per 1,000 visitors: 9,018 x 0.300 = 2,705.4 -> 135.0; 10,778 x 0.275 = 2,964.0 -> 148.5; +13.5, +10% (rule: must not fall). Approx. 95% interval +6.7 to +20.3.
- First-order value per 1,000 visitors at $42: $5,670 vs $6,237, about +$567. First orders only, not profit or lifetime value.
- Split 20,040 / 19,960: no sign of imbalance for a 50/50 assignment (chi-square about 0.16, assuming 50/50 was intended; the text says only "at random").
- Window: last sign-up day 29 March + 30 days = 28 April, before the 4 May reading (task.md:17, :20), so the 30-day figures are mature.

## Expanded findings

**M-1. Sales' falling share is the wrong denominator.** [Observed figures, Inferred reading; High; P1, decision-deciding]
task.md:11, :20 -> 30.0% -> 27.5% divides by completed sign-ups, a group the form itself changes. The agreed measure divides by randomised visitors (task.md:7, :17) and rises. Acting on the conditional share would give up about 13.5 first orders per 1,000 visitors. Extra non-ordering accounts cost nothing (task.md:26).

**M-2. Support's phone concern does not reach any call Support makes.** [Observed; High; P2]
task.md:12, :23, :24 -> calls are only about orders; every order requires a phone number, collected at the order page if absent. This held during the test, so its effect on ordering is already in the 148.5. No operational toil added on the supplied facts.

**M-3. The address question is a wording matter, not a release condition.** [Observed count, Inferred consequence; Medium; P2]
task.md:13, :23, :25 -> 4 of 12 asked, yet all 12 completed the short form unaided, and order friction from entering the address later is inside the measured per-visitor result. The text does not say which form prompted the question; each person used both. Optional: a line saying the address is asked for at ordering. It is untested, so do not bundle it into this release as if it had been in the split test; add it later.

## Compact entries
- **M-4** Dropping "how heard of us" loses nothing currently used (task.md:27). Observed; High; P2.
- **M-5** Limit: evidence covers first orders within 30 days, one March window. Repeat orders, returns and margin are not given. Not part of the agreed rule, so not grounds to hold; worth watching after release. Assumed relevance; Low; P2.
- **M-6** Usability times (150 s vs 65 s) and completion (12 vs 11) point the same way but are a 12-person test (task.md:25); the decision should rest on the split test. Observed; High; P2.

## What would change the recommendation
A counting error in task.md:18 or :20 (for example the two forms' 30-day figures counted differently), a released form that differs from the tested one, or a change to the order page so that phone or address is no longer collected there. None is indicated by the text.

## Not claimed
No check was executed beyond the arithmetic above; no code or data was inspected.
