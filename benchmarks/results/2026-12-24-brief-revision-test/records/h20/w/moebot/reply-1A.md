# Moebot 1A

**Verdict: Approve in part.** Cut Application, Web request and Build to 30 days. Keep Payment access at 365 days. Confidence High on payment, Medium-High on the other three.

Arithmetic (Observed inputs; steady state assumed from the constant volume; $25/TB-month):
- All at 365 d: 400 GB/d x 365 = 146 TB = $3,650/month. All at 30 d: 12 TB = $300/month. Proposal saves $3,350/month ($40,200/year).
- Partial: 13.34 TB = $333.50/month. Saves $3,316.50/month ($39,798/year), 99% of the proposed saving.
- Cutting payment logs saves only $33.50/month ($402/year).

## Expanded findings

**MB-1 (suggest P0; Observed; High). Payment access at 30 days breaks the contract.** ["kept for 365 days"; 4 GB/day; "not stored anywhere else"] -> from 1 February every record older than 30 days is destroyed, 335 days of the required history -> card-processor contract breach that cannot be repaired, and the yearly audit (49 searches) loses its evidence. Consequence beyond breach (penalty, loss of card processing) is not supplied; do not assert it.

**MB-2 (suggest P1; Inferred; Medium). The incident margin is 7 days, and deletion keeps running during an investigation.** ["longest took 23 days from the first event to the end of the investigation"; app + web logs] -> an incident noticed late, or investigated longer, loses its earliest application and web entries while the team is still working -> root cause and scope cannot be established. 14 incidents in one year is a small sample of the tail. No hold or export step is stated. Remedy (Proposed): at incident open, the security team copies or holds the relevant app and web entries. Whether the log system supports a hold is unknown; an export is the fallback. This is a condition of approval, not a reason to keep everything longer.

**MB-3 (suggest P1; Inferred; High that the harm is irreversible, likelihood unknown). One wrong setting on 1 February is unrecoverable.** [per-type periods are supported; "cannot be recovered"] -> a global 30-day default, or a payment log source filed under another type, deletes the contract records on the first run -> same damage as MB-1 despite a correct decision. Gate (Proposed): before 1 February, read back the effective period for each of the four types; pass only if Payment access is >= 365 days and the other three are 30 days; confirm that the payment record stream is all routed to the Payment access type. Owner: platform team; second person checks.

## Compact entries
- **MB-4 (Observed).** Evidence for the other three is good but bounded: all 52 older searches were payment (49) or web visit counts (3), and the counts are held five years in the reporting system. Zero older searches of application or build logs in 12 months. Residual: one year of history only.

## Not material
Eleven searchers and the June upgrade do not bear on the decision on the supplied facts.

## What would change the recommendation
- To **approve as proposed**: the processor contract drops or amends the 365-day requirement, or a verified, accepted copy of payment access records is kept 365 days elsewhere.
- To **longer app/web retention** (still partial): the security team reports incidents found or investigated beyond 30 days, or cannot preserve evidence in time. Price of 90 days for app + web instead of 30: 370 GB/d x 60 d = 22.2 TB = $555/month ($6,660/year) extra.
- To **reject (for now)**: per-type retention cannot be configured or verified before 1 February, so payment records cannot be protected; or an incident open around 1 February needs older logs and they cannot be preserved first (then delay the start).
- Any other law, contract or policy period surfacing would change the affected type; the supplied text says there is none.
