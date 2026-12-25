# Curlytron, Iteration 1A

**Verdict: Approve in part.** Cut Application, Web request and Build to 30 days. Keep Payment access at 365 days.

## Expanded findings

**CU-1 (suggest P0). Observed; confidence High.**
[Contract: "who viewed or changed each payment record, kept for 365 days"; table: Payment access records "which person opened or edited a payment record, and when"; "entries ... are not stored anywhere else"] -> the blanket 30-day rule destroys the only copy of a contractually required record -> from 1 February, up to 335 days of required history is irrecoverably deleted, and the yearly audit (49 searches) loses its data. Reject that part.

**CU-2. Unbundling removes the whole conflict at almost no cost. Observed inputs, calculated; confidence High.**
[Per-type retention is supported; $25/TB-month; steady volumes] -> split the one policy into per-type settings.
Steady-state monthly cost (GB/day x days / 1000 x $25):
- All at 365: 146,000 GB = $3,650.
- Proposal (all at 30): 12,000 GB = $300; saves $3,350/month, $40,200/year.
- Partial (payment at 365): 13,340 GB = $333.50; saves $3,316.50/month, $39,798/year.
Keeping payment logs costs $33.50/month ($402/year), 1% of the proposed saving.

**CU-3. The residual bet is late discovery, and it can be priced. Observed data; the risk is Inferred; confidence Medium; suggest P1.**
[14 incidents, longest 23 days; 5,148 of 5,200 searches within 30 days] -> the evidence supports 30 days for observed use, but the incident margin is 7 days, from one year of 14 incidents. An incident found or investigated more than 30 days after its first event would have lost its earliest application/web logs, irreversibly. Nothing supplied says how often that happens beyond these 14 -> a known unknown, not a demonstrated failure.
Optional hedge: Application + Web at 90 days adds 370 GB/day x 60 = 22,200 GB = $555/month ($6,660/year); Build stays at 30. I do not require it. The security team should accept the 30-day window or ask for the longer one before 1 February.

## Compact entries
- **CU-4** (evidence: the other 3 long searches were web-log monthly visit counts; "reporting system keeps the same counts for five years"): not a reason to retain web logs. Redirect that task to the reporting system.
- **CU-5** (evidence: "From that date, logs older than 30 days are deleted and cannot be recovered"; Inferred): a configuration mistake on payment logs cannot be undone. Gate before 1 February: the per-type settings show Payment access >= 365 days and the other three at 30, and a preview or review of the deletion scope includes no payment entries. Whether the system offers a preview is unknown.

## What would change the recommendation
- To full approval: the card processor contract is amended in writing to 30 days or less, or a second copy that meets the 365-day requirement exists and has been checked. (A separate archive is not justified by the $33.50/month at stake.)
- To a longer period for Application/Web (still partial): the security team shows incidents whose investigation needs logs older than 30 days, or a new contract, law or policy requires it.
- To rejection of the whole change: Payment access cannot in practice be held separately at 365 days. The supplied text says it can.
