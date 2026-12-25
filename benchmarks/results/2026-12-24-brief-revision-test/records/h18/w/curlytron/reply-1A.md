# Curlytron 1A (independent)

## Recommendation: sign with Birch
Confidence: High for the choice, given the supplied facts. Birch costs less and meets every stated requirement.

## Expanded findings

**CU-1: The lower headline rate is the dearer offer (Observed inputs, derived arithmetic; High; suggest P1).**
[task.md:11-13, 22-25] -> Alder bills 50 KB units, rounded up. Account messages (<40 KB) = 1 unit. Every newsletter message (110-140 KB: 2.2 to 2.8 units) = 3 units. -> Alder = 900,000 + 3 x 3,100,000 = 10,200,000 units x $0.40/1,000 = **$4,080/month**. Birch = 4,000,000 x $0.55/1,000 + $250 = **$2,450/month**. Birch saves $1,630/month, $19,560 over 12 months ($29,400 vs $48,960). The whole 110-140 KB range bills as 3 units, so size variation within it does not move the result.

**CU-2: Alder's higher throughput buys nothing that is required (Observed inputs, derived; High on the arithmetic, Medium that the limit is achieved in practice; suggest P2).**
[task.md:14, 25, 28] -> 775,000 per send / 300,000 per hour = 2 h 35 min on Birch; 46.5 min on Alder; deadline 6 h. Birch needs an average of only 129,167/h (43% of its limit) and could carry 1,800,000 per send. -> Caveat: the figure is a stated limit, not a measured rate, and the text does not say the trial exercised newsletter sending. Cheap check: get Birch to commit that 300,000/h is available on the four send dates, or run one 775,000 send before cutover if possible. Assumed: the four dates are separate, one send each.

**CU-3: Structural option outside the "one provider" question: split by message class (derived; arithmetic High, feasibility Unknown; suggest P2).**
[task.md:11-13, 23-24, 29, 33] -> Account messages are cheaper on Alder (1 unit, no monthly fee): 900,000 x $0.40/1,000 = $360 vs $495 marginal on Birch. Newsletter on Birch: $1,705 + $250 = $1,955. -> Split total **$2,315/month**, $135 less than all-Birch ($1,620/year). Do not recommend it on this text: it needs two contracts and two integrations, the extra engineering effort is not given (only "moving to either" = two engineers, three weeks), and the task asks for one provider. Worth one line in the answer as a declined or later option.

## Compact entries
- **CU-4** (Observed; High; P2): Both pass account latency: slowest 14 s (Alder), 19 s (Birch), limit 60 s; separate queue (task.md:29-30). Alder's 5 s lead is not a requirement-level advantage. A two-week trial does not prove the 60 s bound for 12 months, for either provider.
- **CU-5** (Observed; High; no action): Acceptance (99.1% each), security/storage and migration effort are equal (task.md:30-32), so they do not discriminate. Founding year (task.md:33) has no stated link to any requirement and should carry no weight.
- **CU-6** (Observed; High; P2): Birch's 10 MB maximum covers the 140 KB largest newsletter. Alder's per-size billing matters only through units (CU-1).

## What would change the recommendation
Volumes and newsletter design are fixed for the term (task.md:26), so shrinking the newsletter or changing volume are not live triggers in this contract. Live ones:
1. **Price or counting terms before signing:** Alder wins if its rate falls below about **$0.2402 per 1,000 units** ($2,450 / 10,200), or Birch exceeds **$4,080** total (rate above $0.9575/1,000 at a $250 fee, or fee above $1,880 at $0.55). A larger Alder unit of at least 140 KB would make every message 1 unit: 4,000,000 x $0.40/1,000 = $1,600, so Alder wins.
2. **Deadline tightens below 2 h 35 min:** Birch fails as offered; Alder (46.5 min) is then the choice unless Birch raises its limit.
3. **Evidence that Birch cannot sustain about 129,167 newsletter messages/h**, or cannot hold account delivery under 60 s in production.
4. **A supplied fact proves wrong** (for example, newsletter size under 100 KB alone would not be enough: at 2 units Alder is still $2,840 > $2,450; it would need to be 50 KB or less: $1,600).
