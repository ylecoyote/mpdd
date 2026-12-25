# Larrynator, Iteration 1A

## Verdict
**Approve in part.** Cut Application, Web request and Build to 30 days. Keep Payment access at 365 days. Confidence High on Payment, Medium on the other three (incident tail).

## Arithmetic (task.md volumes; $25/TB-month; 1 TB = 1,000 GB; steady state)
| Type | 365 d $/month | 30 d $/month | Saving $/month |
|---|---|---|---|
| Application | 2,372.50 | 195.00 | 2,177.50 |
| Web request | 1,003.75 | 82.50 | 921.25 |
| Build | 237.25 | 19.50 | 217.75 |
| Payment access | 36.50 | 3.00 | 33.50 |
| Total (146 TB -> 12 TB) | 3,650.00 | 300.00 | 3,350.00 |

Partial approval costs $333.50/month and saves $3,316.50/month ($39,798/year), 99% of the proposal's $40,200/year.

## Expanded findings

**L-1 (suggest P0): Payment access at 30 days breaks a contract.**
- Anchor: "requires a record of who viewed or changed each payment record, kept for 365 days"; "entries ... are not stored anywhere else"; "cannot be recovered". The yearly audit also made 49 searches older than 30 days.
- Invariant: every payment access entry younger than 365 days must exist.
- Failure: on 1 February, entries 31 to 365 days old are deleted permanently, the contract is breached and cannot be cured for that period. The gain is $402/year.
- Basis: Observed (requirement, deletion), Inferred (breach). Confidence High.
- Fix: exclude this type. The system already supports per-type periods, so this is a setting, with no new state (principle check not needed).

**L-2 (suggest P1): 30 days covers observed incidents with a thin, unproven margin.**
- Anchor: 14 incidents; longest 23 days "from the first event to the end of the investigation", using application and web request logs.
- Invariant: logs from an incident's first event must survive until the investigation ends.
- Failure: an incident whose first event is found late, or that runs more than 7 days longer than the longest seen, loses its earliest application and web entries. A maximum over 14 cases in one year is not an upper bound.
- Basis: Observed (23 days), Assumed (longer cases can occur; no frequency supplied). Confidence Low on likelihood. This does not block on the supplied facts.
- Price of the alternative, for the decision owner: Application plus Web at 90 days is $832.50/month against $277.50 at 30, so $555/month ($6,660/year) extra. 90 is an illustrative figure, not a derived requirement.

**L-3 (suggest P1): the usage evidence supports 30 days for the other three types.**
- Anchor: 5,148 + 49 + 3 = 5,200 searches. All older-than-30-day searches were Payment (49) or Web request (3). The 3 web ones counted monthly visits, which the reporting system keeps for five years. Application and Build had none. No other contract, law or policy applies.
- Basis: Observed. Limit: 12 months of history only.

## Compact entries
- **L-4**, gate before 1 February: the deletion cannot be undone, so check that the configured periods read Application 30, Web 30, Build 30, Payment 365 before activation. Pass: exact match. Fail: do not activate. Basis: "From that date, logs older than 30 days are deleted and cannot be recovered."
- Not material: the number of people with search permission (eleven) and the June upgrade do not affect the decision.

## What would change the recommendation
- **To reject (keep all at 365 for now):** the system cannot in fact hold Payment at 365 while cutting others (contradicts a supplied fact), or that setting cannot be confirmed before 1 February, in which case delay the start.
- **To a longer period for Application and Web:** evidence of an incident found or investigated more than 30 days after its first event, or a stated need to cover that case.
- **For any type:** a newly identified contract, law or policy with a longer period, or a real use of logs older than 30 days that the 12-month search record missed. For Web, the reporting counts proving not equivalent.
- **To full approval:** the card processor contract changes to 30 days or less, or a compliant copy of the payment record with 365-day retention exists and is shown to work. The yearly audit need would also have to go or be met by that copy.
