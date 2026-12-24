# Larrynator: Phase 3, release measure and pass rule (F-05, F-14, F-15)

I still hold my earlier context. Status: **Proposed**, not executed; implementation unverified.

- **One definition.** Compute a value for every assigned visitor, zeros included, so buyers are not a selected comparison group. Clock starts at first exposure.
- **Retention is conditional on the observed first rebill.** History supplies only its shape. Treatment is also stressed, and the interval excludes error in the historical curve, so show that separately.
- **No verdict is not a pass.** A missing input holds release and keeps the current page.

```
day 0      = visitor's first exposure; window [0, 360)
W          = purchase window from day 0, fixed before launch (open)
t_p        = first purchase day; purchases at t_p >= W count as 0 in both arms
monthly k  = charge due at t_p + 30k, counted only if t_p + 30k < 360
annual     = the one charge at t_p; renewal excluded
k = 0, 1   = observed cash (k = 1 collected by t_p + 35)
k >= 2     = 0 if k = 1 unpaid; else price × H_k/H_1 × λ
H_k        = sourced historical share still paying at charge k, current price
λ          = 1 for control; treatment: 1 (base) and λs < 1 (stressed)
V_i (USD)  = cash above, net of observed refunds, less historical
             later-refund expectation
V_arm      = sum(V_i) / N_assigned_arm
D          = V_treatment / V_control - 1
PASS       = lower 95% bound of D > -m in base AND stressed
             (if owners require a gain: replace -m with 0)
λ*         = treatment λ at which PASS just fails (always reported)
interval   = two-sided, resampling whole visitors
read       = once, after last enrolment + W + 35 days
```

| Missing or failed input | Result |
| --- | --- |
| m, gain-or-no-loss choice, W, λs, owner or clock rule not fixed | Do not launch |
| Order-value variance (sizing) | Sizing unverified; do not launch |
| H_k unavailable | No pass; report break-even; release only if a named decision-maker accepts a sourced assumption |
| Later-refund rate unavailable | Predeclare a sourced assumption, else hold |
| Split check fails (p < 0.001, provisional) | Discard the run |
| Follow-up or cash records incomplete | No read; unpaid and unknown are recorded separately |

| Check (all must hold before use) | Expected |
| --- | --- |
| Monthly, t_p = 0, all charges retained | 12 charges, days 0-330; day 360 excluded |
| Monthly, t_p = 31, all retained | 11 charges, days 31-331 |
| Annual, t_p = 0 | 1 charge; renewal excluded |
| First rebill unpaid | No modelled later charges |
| Non-buyer | V_i = 0, still in denominator |
| Identical arms, λ = 1 | D = 0 |

**New finding L-11 (P2; Inferred; Medium):** without a fixed W, late buyers have no observed rebill at the read and arms can be handled inconsistently. W is covered by the launch hold above. Purchases after W remain a stated residual.

**Objection to adjudications:** none.
