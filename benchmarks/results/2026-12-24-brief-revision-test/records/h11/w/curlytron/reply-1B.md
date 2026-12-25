# Curlytron 1B

## 1. Critique of Moebot

- **M-1, M-2, the LIMIT = 15 fix: agreed.** It matches C-2, and its replay figures (116 served, 16 gives 124) check out by arithmetic.
- **M-3 (`WINDOW_MS = 65_000`): reject this value (Revised).** The batch ends at about t=64.96 s (task.md:45), so the window opened at t=0 would not reset during it. Each process would admit only 14 batch calls, **56 in all instead of 116** (Inferred), for a delay figure nobody has supplied. It would also fail M's own gate cell C1, which expects 116. `61_000` keeps 116 and still allows 1 s of delay variation.
- **M "Cost: ... No supplied fact sets a minimum served count": true but incomplete.** For a steady client, 15 per process means about 60 calls/min where the code as written allows about 100 (task.md:10, :40), so the release note to the operator should say this number.
- **M-4 operating rule: too vague to act on, and the residual is larger than "a fresh allowance" suggests.** With LIMIT = 15, if all 4 processes restart at about t=62 s, each can admit up to 14 + about 12 + 15 = 41, well over 120 in total (Inferred). The rule should be: no planned restart or deploy during this client's batch or in the 61 s after it, with a named owner for unplanned restarts.
- **M gate:** C1-C3 are sound for a release. Add the as-written code as a negative control (C1 must give 196), so the test is seen to fail.
- Principle check on M's fix: same owner, no new state or coordination; it bounds the failure for processes that stay up. Nothing further is needed.

## 2. Release fix I support

```ts
const WINDOW_MS = 61_000;
const LIMIT = 15; // supplier: max 120 per 60 s = 4 processes x 2 windows x 15
```

- I prefer this to the sliding logs for this release. L-1's version (25 per process over 65 s) is safe but, by the same arithmetic, serves this client only 96 of the batch, **fewer than** the two-constant change (116), while adding per-call timestamps and a new sweep. My C-3 (30 over 61 s) serves 120; it is worth its code only if steady clients need more than 60/min.
- The margin is mine and Assumed. If the operator has measured delay to the supplier, size it from that, but keep the window below about 64 s for this client's sake.
- **F-04:** not a reason for more code, but it must be **settled before release**: record the deploy rule above and name who accepts the crash-restart risk. The reason is that the penalty is a 24 h account-wide suspension, and the chance that a random restart hits the batch is small but not zero.

## 3. Registry

F-01 to F-06 keep the meaning of C-1 to C-6. No change. F-02 covers my C-2 bound; the constants are a remediation, not part of the finding.

## 4. New material finding

- **C-7 (P2, Inferred, High): the window length is not a free safety knob.** With a fixed window anchored at this client's t=0 calls (task.md:16-17, :45), any `WINDOW_MS` of 65 s or more removes the mid-batch reset and roughly halves its served batch (116 to 56 at LIMIT = 15). The release gate should assert the served count as well as the 120 ceiling.
