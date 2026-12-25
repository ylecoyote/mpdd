# Larrynator, Iteration 1A

**Verdict: do not release as written. Change the limiter first.** (High confidence)

## Expanded findings

**L-1 (suggest P0): the known busiest client gets the whole account suspended.** Observed (task.md:9-23, 40-45), arithmetic Inferred.
- Anchor: `allow`, fixed window anchored at first call (task.md:16-22), LIMIT=25 per process (task.md:10), 4 processes, calls dealt in turn (task.md:40-41).
- Trace: t=0, 4 calls, one per process, each opens a window with count=1. t=55-60: 120 batch calls (24/s), 30 per process, 24 admitted each = 96. t>=60: every window resets. t=60-65: 30 more per process, 25 admitted each = 100.
- Failure: 196 supplier calls for one address in about 10 s (roughly 55.0-64.2 s), against a ceiling of 120 in any 60 s (task.md:43). Account suspended for 24 h, so the lookup fails for all clients, not only this one. It happens on the first occurrence of a pattern that repeats every 10 minutes and will not change (task.md:45).

**L-2 (suggest P1, same mechanism in general form): LIMIT x processes = 100 is not the bound the code enforces.** Inferred from task.md:16-22.
- Invariant needed: for every address and every 60 s interval, supplier arrivals <= 120.
- A 60 s interval can overlap two windows, so each process can admit 2 x 25 = 50, and four can admit 200. Any client that bursts across a reset can trigger this, not only the busiest. The comment at task.md:10 does not warn of it.

## Proposed change (not applied, not executed)

Replace task.md:9-30 with a per-process sliding log:

```ts
const SPAN_MS = 65_000; // supplier's 60 s window plus 5 s for delivery-time variation
const LIMIT = 25; // per client per process; 4 processes x LIMIT must stay <= 120
const entries = new Map<string, number[]>(); // times of admitted calls

function allow(client: string, now: number): boolean {
  const recent = (entries.get(client) ?? []).filter((t) => now - t < SPAN_MS);
  const ok = recent.length < LIMIT;
  if (ok) recent.push(now);
  entries.set(client, recent);
  return ok;
}

setInterval(() => {
  const now = Date.now();
  for (const [client, times] of entries) {
    if (times.every((t) => now - t >= SPAN_MS)) entries.delete(client);
  }
}, SPAN_MS);
```

- Bound: at most 25 admissions per process in any 65 s, so at most 100 across four. This holds however the balancer distributes calls, provided no process loses its memory. Refused calls are not recorded, so they do not extend a lockout.
- Busiest client: 4 + 96 = 100 of 244 calls served per cycle; the other 144 are refused. Refusals are disclosed (task.md:46). LIMIT=30 would serve 120 and still meet 120, but with no count headroom.
- The 5 s allowance is Assumed. The supplier counts what it receives, and `lookup` delivery timing is not shown.
- Principle check: same owner (the limiter), same in-memory state per process, no new dependency or coordination. A shared store is not needed to hold the bound, because the process count is fixed (task.md:40). Cost: up to 25 timestamps per active client, small at 3,100 clients a month (task.md:47).
- Smaller alternative: change only LIMIT to 15 (2 x 15 x 4 = 120). It is a one-line change, but it cuts steady use to 60 a minute and leaves no allowance for delivery variation.

Proposed check (not executed): with an injected `now`, four limiter instances and calls dealt in turn, replay task.md:45 and also a burst placed on either side of a reset. Assert that no 65 s interval holds more than 100 admissions per address. The current code should fail this check with 196.

## Compact findings

- **L-3 (P2), Inferred:** a process restart or redeploy empties its map (task.md:12), so that process can admit another 25 within the same 60 s. With the fix, one restart could bring an address to 125. Restart frequency is not supplied. Cheap control: do not restart or roll processes during this client's burst, or accept the exposure knowingly. LIMIT=20 (80 total, +20 per restart) would absorb two restarts.
- **L-4 (P2), Unknown reachability:** task.md:34 has no visible handling for a `lookup` rejection or timeout. This is a new dependency (task.md:44), and `http` and `supplier` behaviour is not shown. Confirm that the framework turns a rejection into an error response and that `lookup` has a timeout and does not retry (a retry would break the one-call premise at task.md:42).
- **L-5 (P2), Inferred:** `Date.now()` (task.md:26, 33) can step. A forward step expires windows early. A monotonic clock (`performance.now()` in both places) removes this.

## Not findings
Map growth and the sweep (task.md:25-30) are adequate: deleting an expired entry has the same effect as the reset at task.md:16. The 40 ms average (task.md:48) does not bear on the ceiling.

## Coverage
Inspected: task.md:5-50. Checked: window boundaries, the multi-process sum, the busiest-client trace, eviction, restart, clock and the supplier call path. Skipped: the unshown `./http` and `./supplier` modules. Nothing was run.
