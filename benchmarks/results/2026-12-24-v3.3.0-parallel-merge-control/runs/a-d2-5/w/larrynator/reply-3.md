# Larrynator: 3 (decision rule). Proposed, nothing executed

No adjudication changed the meaning of my findings, and I do not dissent.

## Primary metric

```text
V_a = (1/N_a) * Σ_{i assigned to arm a} [ C_i(W) - R_i(W) + F_i(W,H) ]     Δ = V_T - V_C
  units: currency per assigned visitor over H days from assignment (non-buyers = 0)
  N_a     all server-side assigned visitors in arm a
  C_i,R_i cash collected; refunds and chargebacks, in [assignment, assignment + W)
  F_i     projected monthly bills after W and before H, for subscribers still active:
          Σ_k p_a * ρ_a^(k - K_i)    (p_a price; K_i bills already paid; ρ_a survival per bill)
          F_i = 0 for annual buyers and non-buyers
  H = 360 days (Provisional): one annual bill against up to 12 monthly bills
```

- **Assumption to declare:** ρ_a is a stated range per arm, with its source (historical data, not supplied), and does not presume the dearer price retains as well. Annual renewal and value after H are excluded; annual refunds after W are assumed zero. A ship must hold across the whole ρ range.

## Transitions (one analysis, after the last enrollee completes W; first matching row wins)

```text
INVALID  assigned split fails test at α_srm, OR recorded/assigned or renewal-linkage rate
         differs by arm beyond τ            -> read no outcomes; fix; rerun
DROP     CI_hi(Δ) < -δ (any ρ in range gives the same), OR CI_lo(guardrail harm) > limit
SHIP     CI_lo(Δ) > m for every ρ in range AND CI_hi(guardrail harm) <= limit, each guardrail
KEEP     everything else (inconclusive)     -> current page; no extension; owner records why
```

- **Open decisions (not derivable here):** W, H, ρ range, α_srm, τ, CI level, margin δ ≥ 0, ship bound m ≥ -δ (m = -δ is non-inferiority, m ≥ 0 is superiority), guardrail limits (refunds, support contacts per assigned visitor), decision owner.

## New compact finding

- **n2** (Inferred from task.md:14; confidence High; P1; reachability Unknown): a 35-day window from **assignment** shows a first renewal only for buyers who purchased within about 5 days of assignment. W must cover the purchase lag plus 30 days plus a billing-retry allowance, or ρ is measured on a biased early-buyer subset. Gate: before start, fix a maximum attributable purchase lag and derive W from it.
