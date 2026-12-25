# Curlytron 1A

**Position: do not release as written. Change the limiter first.**

## Expanded findings

**C-1 (suggest P0; confidence High): the busiest client's own pattern gets the account suspended.**
- Anchor: task.md:16-21 (window fixed at the client's first call, then reset), task.md:10 and :40-41 (25 per process, 4 processes, calls in turn), task.md:43, :45.
- Chain (Inferred by arithmetic on supplied facts; not run): the 4 calls at t=0 open one window in each process (count 1). The batch is 240 calls over 55-65 s, 24/s, so 6/s per process. During 55-60 s each process gets 30 and admits 24. At t=60 each window resets; during 60-65 s it gets 30 more and admits 25. Total: 4 x (24 + 25) = **196 supplier calls for one address in about 10 s**, against a threshold of more than 120 in 60 s.
- The composition is what breaks it. The 4 harmless early calls place the window reset in the middle of the batch. A test that sends the batch alone admits only 100 and passes.
- Impact: the whole account is suspended for 24 h (task.md:43) on the first full cycle of a pattern that repeats every 10 minutes and will not change (task.md:45). Every client loses lookup, since the supplier call replaces the local table at this release (task.md:44, Inferred).

**C-2 (part of the same fix; confidence High): delete the failure class with constants, not new machinery.**
- Anchor: task.md:9-10, :16, :40, :43.
- Invariant: windows in one process start at least W apart, so any span of length W touches at most 2 of them. One process therefore admits at most 2 x LIMIT in any such span, and 4 processes at most 8 x LIMIT. 8 x LIMIT <= 120 gives **LIMIT <= 15**. This holds whatever the arrival pattern or balancer distribution, with no shared store and no new state.
- Proposed operation:
```ts
const WINDOW_MS = 61_000; // 1 s above the supplier's 60 s, for uneven delivery delay
const LIMIT = 15;         // 2 windows x 4 processes x 15 = 120
```
- Busiest client under this (Inferred): 1 + 14 admitted per process in the first window, 15 in the next, so 116 of the 240 batch calls are served. The sweep at task.md:25-30 needs no change.
- The 1 s margin is my assumption. No delay between `allow` and supplier receipt is supplied; delay variation larger than the margin would void the bound.
- Trade-off: a steady client gets about 60 calls/min across the 4 processes (today's code gives about 100; today's service has no limit, task.md:44). Demand of other clients is not supplied.
- Principle check: it removes the burst-at-reset failure by bound; each process still owns its own counts. The number 4 and the 120 threshold are encoded in LIMIT, so put the formula in the comment. That is acceptable because the process count is fixed (task.md:40).

**C-3 (alternative, if 60/min is too tight): per-process sliding log.**
- Keep the timestamps of admitted calls per client; drop those older than 61_000 ms; refuse when 30 remain. 4 x 30 = 120 in any span, so steady clients get about 120/min.
```ts
const entries = new Map<string, number[]>();
function allow(client: string, now: number): boolean {
  const log = (entries.get(client) ?? []).filter((t) => now - t < 61_000);
  const ok = log.length < 30;
  if (ok) log.push(now);
  entries.set(client, log);
  return ok;
}
// sweep: delete when log.length === 0 || now - log[log.length - 1] >= 61_000
```
- For the busiest client it serves 120 of the batch, only 4 more than C-2 (Inferred). So C-2 is my recommendation for this release, and C-3 only if there is a known need above 60/min.
- Do **not** just keep fixed windows and set LIMIT = 30: that allows up to 240.

## Compact entries
- **C-4 (P2, Inferred):** counts are in memory (task.md:12, :40). A process restart inside a window forgets its admits, so the 120 bound does not hold across a restart. With C-2, one restart can add up to 15 per 61 s for one address. Gate or operating rule: after a restart, the risk is accepted by an owner, or the process refuses supplier calls for one window (that refuses all clients on it for 61 s).
- **C-5 (P2, Unknown):** task.md:34 has no handling if `lookup` rejects. What the framework does then is not supplied. The call has already been counted, which errs on the safe side.
- **C-6 (P2, Inferred, low):** `Date.now()` (task.md:26, :33) is wall-clock time; a forward clock step ends windows early. A monotonic clock (`performance.now()`, used in both places) removes that.

## Not concerns on the supplied facts
Memory: 3,100 clients a month (task.md:47) with expiry sweep is small. The 40 ms average (task.md:48) does not change the admission arithmetic. `clientAddress` cannot be spoofed (task.md:41).
