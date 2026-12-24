# Curlytron Phase 2

My earlier context is retained. Arithmetic is by hand and approximate. No checks were executed against data.

## 1. ML-1

- **Cut the horizon at 360 days per buyer and the annual-renewal assumption drops out.** Larrynator's "cash by day H" is tilted for a short H, and a calendar H also gives early enrollees more rebills than late ones. Use value per assigned visitor over days [0, 360) from that visitor's purchase: annual is one charge net of refunds; monthly is price x (S0 + ... + S11), where S_k is the share still paying at charge k. The only unknown is then the monthly survival curve. The rerun can observe first charge, refunds and the first rebill (35-day follow-up, so about 63 days in total for 28 days of enrolment). S2 onward must come from historical current-page retention, which is not in the readout. Since that history is at the old price, report the **break-even multiplier** on treatment's later survival (the value at which the release rule just fails) and have the owners judge it against a named source. Annual renewal and anything after day 360 remain a stated residual.
- **Release rule I would adopt:** the point estimate of the V360 difference is at least 0, **and** its lower 95% bound is above -m. The first condition stops a margin from being used to ship an observed loss. m is an owner decision; 5% of control V360 is my **Assumed / Provisional** placeholder. K-1's power figure was for first-purchase revenue with equal order values and does not carry over, because mixing annual and monthly values adds spread. For 80% power at zero true effect, n per arm is about 2 x (2.8/m)² x (0.969 + CV²) / 0.031, with CV the spread of value among buyers. At m = 5% that is about 196,000 for CV = 0 (about 29 days at 13,389 visitors a day) and about 400,000 for CV = 1 (about 60 days). The point-estimate condition also means a truly neutral page passes only about half the time. **Evidence gap:** CV and historical survival. Estimate both from existing billing data before launch. Without them, nobody can say that the rerun can answer the value question, and release stays held by that gate.

## 2. Adjudications

- **F-05a holds, as a claim about the measure.** At day 9 an annual buyer shows their whole first-year charge while a monthly buyer shows one of up to twelve. The size of the tilt depends on a plan-mix shift that the readout does not report, and F-06 hints it may not have happened. I would count F-05 and F-05a as one P0 blocker, not two.
- **F-13 holds, conditionally.** The 5.2% figure is a floor for first-purchase revenue at about 187,000 per arm. It is not the power of whatever measure is finally chosen. P1 is fine provided the sizing gate holds release.
- No other adjudication challenged.

## 3. New material

- **K-2 (suggest P2; Inferred from 30-day billing; confidence High):** an undefined "12-month" measure is ambiguous. A 365-day window holds 13 monthly charges (days 0 to 360), and a window that includes day 365 also picks up the annual renewal, so the boundary alone can move the result. The analysis plan should fix it, as [0, 360) does above.
