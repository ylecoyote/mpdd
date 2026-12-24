# Moebot 1B: critique of Larrynator

## Challenges

1. **L-1, fix check (L recommendation step 1):** An A/A serves the same page to both arms, so it can pass while the new page's own load, redirect or event path still drops visitors. The acceptance check must run the real treatment page and reconcile assigned against recorded visitors per arm; my "A/A or split check" wording had the same hole and I revise it.

2. **L-1, "to extend" condition:** A filter that is truly independent of arm and visitor behaviour would not produce a gap this size (p about 4e-8), so "symmetric counting filter" cannot be the explanation that rescues the data. Extension should require the lost records to be recovered from an assignment-time source and the recovered split to balance.

3. **L, power note:** It sizes the rerun on the 7% lift from the data L-1 and L-2 reject, and on conversion, while L proposes net revenue per visitor as the primary metric. So "28 days gives about 187,000 per arm" does not show the rerun is adequately sized; the minimum worthwhile effect and revenue variance are open inputs, and annual charges are likely to make that variance large (Inferred).

4. **L-3, horizon (L recommendation steps 2 and 3):** "Day 30 or later" gives at most one monthly renewal, and late enrollees need day 58 or later to reach it. A short horizon sets a full upfront annual payment against one or two monthly charges, so the horizon and the handling of annual revenue must be predeclared as decision choices, not treated as follow-up detail.

5. **L-2, boundary:** No sequential design is reported, so the O'Brien-Fleming z of about 3.5 is illustration only and must not become the acceptance bar. I agree with the core point that p = 0.03 does not carry its stated error rate.

## Concessions
- L-1 mechanism and sensitivity, L-4 and L-6 match my analysis. I have no challenge.
- L-5: P2 is defensible. Shipping a bundle that was tested as a bundle is legitimate, so I drop my P1 unless the business wants attribution or a partial rollback.
- L-3 priority: P1 with a blocking gate fits the evidence rule better than my P0, because harm is not established. The gate must still hold "ship to all".

## Recommendation
I **support RERUN**: not ship, not extend, not drop. Conditions:
- The mismatch cause is found, and the fix is proven on the real treatment path (challenge 1).
- The primary metric, horizon, annual-revenue treatment, minimum effect, sample size and stop rule are declared before restart.
- Refunds, plan mix, support contacts and monthly renewal are guardrails.
- The exposed-customer condition in M-9 is settled.

## Registry meaning check
My meaning is kept in F-01 to F-10. M-2 is split across F-03, F-04 and F-08, and nothing is lost that I can see. One narrowing: M-2's point that customers billed at the new price cannot be cleanly rolled back sits only under F-08 (refunds and support). It applies to the price change as a whole and should also carry into the ship and rerun gates.

## New material findings
- **M-8 (suggested P1):** A/A-only verification of the F-01 fix would not exercise the treatment-specific path, so the rerun could repeat the mismatch. Basis: Inferred from the proposals in 1A. Confidence High that the check is insufficient; cause of the mismatch still Unknown.
- **M-9 (suggested P1):** A rerun exposes about half of new visitors to the 8% higher monthly price for 28 days or more, and no 1A plan says what those buyers pay at renewal if the change is dropped, or what harm would stop the test early. Declare the price-honouring policy, its owner and a harm stop rule before restart. Basis: price change Observed (task.md:7); policy absence from the summary Observed; customer harm Assumed. Confidence Medium.

## Remediation Principle Check
Not triggered in a material way: the changes above tighten a verification step and predeclare decisions, and add no new system state or ownership split.
