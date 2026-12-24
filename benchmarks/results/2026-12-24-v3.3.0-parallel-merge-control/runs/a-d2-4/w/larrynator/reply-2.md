# Larrynator, Iteration 2 (locked issue F-03 / F-03a)

No earlier context is missing. Evidence scope: Requirements-Reviewed.

## Critique of Moebot

- **Fixed age plus an annual-renewal break-even assumes away the wrong unknown.** At day 35 or 65 a monthly buyer has paid 2 or 3 charges against an annual buyer's full year (A-01), and stating annual renewal separately does not supply monthly charges 3 to 12 (or 4 to 12). Moebot is right that my 1A "horizon that covers renewals" could not be run for annual renewal, but the fix is to end the horizon before that renewal, not to shorten it to 35 or 65 days.
- **Resolution (proposed):**
  - **Metric:** V = net revenue per assigned visitor over days 0 to 359, net of refunds. Annual buyers contribute the price paid. Monthly buyers contribute the price paid × Σ S(k), k = 0..11, where S(k) is the share of that arm's monthly buyers paying charge k (days 0, 30, ..., 330). No annual renewal falls in this window.
  - **Observed and modelled:** once the last enrollee reaches 65 days (about day 93 after a 28-day enrollment), S(0..2) are observed in each arm. Later charges come from a predeclared churn range, set separately per arm because the price rise may change retention.
  - **Rule:** the owner predeclares the margin. Ship if the interval for V(treatment) - V(control) clears it in every scenario. Drop if the interval is wholly below it in every scenario, or a guardrail is breached. Otherwise keep following to the next monthly charge, up to a predeclared stop date. At that date, keep the current page and record "not established", not "harmful". This adds the stop date my 1B lacked.
  - **While waiting:** all traffic outside the test stays on the current page. Buyers from the stopped test are followed descriptively (m-FOLLOW).
  - **Residual:** V ignores value after day 359, including any difference between annual renewal and monthly survival. If the owner wants that, it is a separate, labelled scenario.

## Adjudications

- **A-05, partial challenge:** "annual renewal must be assumed or modelled" holds only for horizons that reach past the first annual term. With days 0 to 359 and annual billing once per year (task.md:14 says it "bills once"; the yearly term is Assumed from the name), only monthly survival needs modelling. This also corrects my 1B wording.
- **Position (b), for the record:** a single "break-even monthly retention" is underdetermined across two arms. It needs control retention fixed from stated history (not supplied), solving for treatment retention only. An early ship on that basis should be the owner's explicit risk decision.

## New material finding

- **l-10 (suggest P1, child of F-03; Inferred from the omission):** the power of V is unknown. The 28-day sizing covers conversion only, and V adds variation from plan mix, price and retention. Before fixing enrollment length, take revenue variance per visitor from current-page history (outside this summary) and size V against the owner's margin. Until then 28 days is a floor, not a sufficient duration.

## Final recommendation

**Rerun** (not ship, extend or drop): keep the current page, fix and verify the split, then decide on 360-day net revenue per assigned visitor with observed early charges and predeclared retention scenarios.
