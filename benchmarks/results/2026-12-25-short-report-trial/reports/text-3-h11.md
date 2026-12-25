**Do not release as written: your busiest client's normal pattern would get the whole supplier account suspended for 24 hours. Change two constants, then release once the limiter test, restart handling and supplier-failure check below are done.**

## Why

**1. The busiest client breaks the supplier's cap.** Its 4 early calls start a 60-second window in each of the 4 processes. Those windows reset halfway through the batch, so each process allows a fresh 25. By calculation, 196 supplier calls go out for one address in about 10 seconds, against a cap of 120 in any 60 seconds. The suspension affects every client, and the pattern repeats every 10 minutes.

**2. The limit is wrong for any client, not just this one.** A 60-second span can touch two windows in each process, so the code permits up to 4 × 2 × 25 = 200 calls. The fix is to replace the two constants:

```ts
const WINDOW_MS = 62_000; // supplier's 60 s + 2 s assumed allowance for uneven delivery delay
// Supplier suspends above 120 calls per address in 60 s. A span of one window touches
// at most 2 windows per process: 4 processes x 2 x 15 = 120. Keep WINDOW_MS <= 62_500.
const LIMIT = 15;         // calls per client, per process
```

This holds for any arrival pattern, provided delivery delay to the supplier varies by no more than 2 seconds and no process loses its counts. It needs no shared store.

**The cost is more refusals.** The busiest client gets 120 of its 244 calls served in each cycle (116 of the 240 in the batch). Any client is held to at most 60 calls per 62 seconds, against about 100 a minute in the code as written and no limit today. Clients have been told calls may be refused, but not, as far as the facts show, how many.

**3. A restart wipes a process's counts.** A restart during a burst can allow up to 15 extra calls per restarted process, enough to pass 120. Go-live itself is safe, because the current version makes no supplier calls. Later planned restarts can be covered by procedure: stop one process, wait at least 62 seconds, then start its replacement, with the old and new never running together. This assumes the load balancer skips a stopped process. It does not cover a crash with automatic restart.

**4. Supplier failures have no visible handling.** The handler does not catch a failed `lookup` or show a timeout. The `./http` and `./supplier` code was not supplied, so this may already be handled. If a failure can end the process, it also causes the restart problem above.

## What to do

**Before release**

1. Make the two-constant change.
2. Test it with a simulated clock and 4 separate limiters taking calls in turn. The current code should fail with 196 calls. The new code should serve 116 of the batch, and no 62-second span should exceed 120 for any tested pattern, including bursts on both sides of a reset.
3. Adopt the planned-restart procedure above for deploys and other restarts.
4. For crashes, either set the process supervisor to wait 62 seconds before restarting, and confirm it does, or have a named owner accept the risk of suspension.
5. Confirm that a failed `lookup` returns an error without ending the process, and that a supplier that never answers is timed out without a second supplier call. You need to choose the timeout.

**Can follow**

- Use `performance.now()` instead of `Date.now()` for both the limiter and the cleanup timer, so a forward clock jump cannot end windows early.

## What would change this

- **Delivery delay varies by more than 2 seconds:** the window must be longer. Above 62.5 seconds, the busiest client gets fewer calls served.
- **Clients need more than about 60 calls a minute:** replace the fixed window with a per-process record of recent call times. That is more code, but can allow about 120 a minute within the cap.

## Basis

This rests on reading the supplied code and facts and doing the arithmetic by hand; nothing was run. The main unknown is how much delivery delay to the supplier varies: the 2-second allowance is an assumption, and the 40 ms average response time does not measure it. I can write up the detailed review record, including the test cases, if you want it.
