# Moebot 1A: independent analysis

**Verdict: change before release.** As written, the busiest client's unchanged pattern suspends the whole supplier account for 24 h. Required change: task.md:10 `LIMIT = 25` -> `LIMIT = 15`.

## Expanded findings

**M-1 (suggest P0). Fixed window x 4 processes lets the known busiest client exceed the supplier cap.** Basis Observed (code, facts) + arithmetic; confidence High. Reachability: the stated pattern (task.md:45), from release day (task.md:44).
- Anchors: task.md:10 (25 per process), :16-18 (window resets to a fresh allowance), :40-41 (4 processes, calls dealt in turn), :43 (>120 in any 60 s suspends), :45.
- Trace: at t=0 the 4 calls open one window per process (count 1). Batch is 24 calls/s over t=55-65. t=55-60: 120 calls, 30 per process, 24 allowed each = 96. At t=60 every window resets. t=60-65: 30 per process, 25 allowed each = 100. **196 supplier calls in 10 s** (> 120). The sweeper (task.md:25-30) only deletes already-expired entries, so its phase does not change this.
- Blast radius: all clients, 24 h, not only the offender (task.md:43). Today's endpoint serves from a local table (task.md:44), so the release turns a working endpoint into one that depends on an account one client can get suspended. The pattern repeats every 10 min, so the first cycle triggers it.

**M-2 (suggest P0, same remedy). The bound must hold for any public client, not only the busiest.** Basis Observed + Inferred; High. A fixed window allows up to 2 x LIMIT per process inside 60 s, so 4 processes give 8 x LIMIT = 200 today. Any caller who times bursts around a window edge can suspend the account. Callers cannot spoof the address (task.md:41) but do not need to.
- Remedy: `const LIMIT = 15; // supplier cap 120 per 60 s / (4 processes x 2 windows)`. Bound: 8 x 15 = 120, not "more than 120".
- Replay of the busiest pattern at 15: per process 1 + 14 before t=60, 15 after; batch served 116 (vs 196), 120 of 244 calls per cycle served including the first 4. Max in any 60 s = 116.
- 16 is not enough: the same replay gives 4 x (15 + 16) = 124.
- Cost: more refusals (124 per cycle vs 44 as written). Clients were told refusals happen (task.md:46). No supplied fact sets a minimum served count.
- Principle note: one constant, no new shared state or coordination. A shared store or sliding-window limiter is not needed to meet the cap with a fixed process count (task.md:40). A sliding window could admit up to 30 per process but adds code; not a release condition.

## Compact entries

- **M-3 (P2; Inferred, Medium). No headroom for timing skew.** task.md:9, :43. The supplier counts arrivals; the limiter counts admissions at send. At LIMIT 15 the theoretical worst case is exactly 120, so delivery delay that varies across a window edge could push a deliberately timed burst over. The busiest client keeps 4 calls of margin. Cheap hardening: `WINDOW_MS = 65_000` (bounds any 65 s of sends to 120, covering up to 5 s of skew). Skew size is not supplied.
- **M-4 (P2; Inferred, Medium). Counts are lost on process restart.** task.md:12, :40. A restart or redeploy inside an active window grants a fresh allowance, so the 120 bound holds only for processes that stay up. Restart behavior is not supplied. Operational rule: do not restart so that a client gets a new allowance within 60 s; or accept this residual (needs an owner).
- **M-5 (P2; Assumed, Low). Supplier failure path is not handled in the handler.** task.md:34. `await lookup(...)` has no catch or visible timeout. `./http` and `./supplier` are not shown, so whether a rejection becomes a 500, a hung request or a process exit is unknown. A process exit would also trigger M-4. This path is new at release (task.md:44). Check those two modules; if neither handles it, wrap in try/catch and `return res.status(502).end()`.

## Checked and found no defect
- Race in `allow`: synchronous, no await between read and write (task.md:14-23).
- Memory: swept each window (task.md:25-30); 3,100 clients per month (task.md:47) is small.
- 40 ms average (task.md:48): does not affect admission arithmetic.

## Proposed gate (not executed)
Decision: release. Claim: no client address can cause more than 120 supplier calls in any 60 s. Method: fake-clock test over 4 independent limiter instances, round robin, on the changed code. Cells (3): C1 busiest pattern, expect batch 116 served and max 60 s count <= 120; C2 60 calls at t=59.999 s after opening calls at t=0 and 60 more at t=60 s, expect max <= 120; C3 success control, 4 calls at once from a fresh client, expect all 4 served. One run each (deterministic). Failure blocks release.
