# Larrynator 3 (Proposed, not applied, not executed)

Earlier context is held; nothing is missing.

- **Assignment invariant.** One server-side record per visitor ID, written before render, sticky, never removed for lack of exposure. Every purchase is credited to that first arm.

```
record: (visitor_id, arm, t_assigned); exposed: bool (separate event)
G1  chi-square(1 df) on assigned n_T, n_C vs 50/50:        fail if p < 0.001
G2  two-proportion test on exposed/assigned, T vs C:       fail if p < 0.001
    by device, browser: diagnostic, threshold 0.001 / number of cells
G1 or G2 fails -> no verdict (neither ship nor drop)
repeat visit: counted once; linked IDs seen in both arms stay, by first assignment; report the rate
unlinkable devices: named residual
fault check (staging): suppress 3% of T exposure events at planned n -> G2 must fail
```

- **Value and month indexing.** Charge k falls on day 30k, k = 0..11. A failed charge not recovered within the grace period g counts as not retained.

```
V_i (currency per assigned visitor) = 0                               non-buyer
                                    = A_i - R_i                        annual
                                    = P_i*(1 + sum_{k=1..11} S_k) - R_i  monthly
R_i = refunds up to data lock = last enrollment + 30 d + g + refund window (days)
rho = s1_T / s1_C (observed first-renewal rates); h_k = baseline survival
S_k(C) = h_k anchored at s1_C
S_k(T) = S_k(C) * min(rho, rho^k)  pessimistic ; * max(rho, rho^k)  optimistic
         capped at S_(k-1)(T); k = 1 uses the observed charge
```

- **Decision boundaries.** The interval must carry retention uncertainty: resample visitors, recompute s1 and ρ each time, and take one two-sided 95% interval at the data lock.

```
D = mean V_T / mean V_C - 1 ; m = fraction of control, fixed before launch
drop: a guardrail fails, or U_opt < -m
ship: else L_pess > -m
else (including L = -m or U = -m): keep current page, inconclusive
mean V_C = 0, s1_C = 0, or no monthly buyers eligible for renewal in either arm while
monthly plans are sold -> rho undefined -> inconclusive
```
