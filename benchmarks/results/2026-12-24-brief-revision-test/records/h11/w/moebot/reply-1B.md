# Moebot 1B: cross-critique

## Larrynator
- **Sliding log at 25 / 65 s:** the bound is sound (at most 100 per 65 s), but it serves only 100 of the busiest client's 244 calls (the t=0 entry expires at t=65, after the batch ends at about 64.96 s), while two changed constants serve 120 with a margin in time. Principle check: it replaces a two-field entry, `allow` and the sweep to solve what constants solve; same owner, no shared state, but more code to get right at release for no gain on the supplied demand.
- **"15 leaves no allowance for delivery variation":** true only at `WINDOW_MS = 60_000`; 61_000 supplies it. The valid part of the objection is steady throughput (60 vs about 92 per minute), and no supplied fact requires more than 60.
- **L-3 "LIMIT=20 absorbs two restarts":** that arithmetic (80 + 2 x 20) holds for the sliding log only, not for a fixed window, and a deploy restarts four processes, not two.

## Release fix I support
```ts
const WINDOW_MS = 61_000; // supplier's 60 s plus 1 s for delivery-delay variation (margin is Assumed)
const LIMIT = 15;         // 2 windows x 4 processes x 15 = 120, the most the supplier tolerates
```
- Busiest client: resets at t=61; per process 1 + 14, then 15; 120 of 244 served; max 116 batch calls plus nothing else inside the same 60 s.
- **I withdraw the 65_000 value in my M-3.** It moves the reset to t=65, after the whole batch, so the busiest client would get 14 batch calls per process: 56 batch calls, 60 of 244 in total. It is safe but halves the served count. Any change to the window must be replayed against task.md:45.

## F-04 (restart)
No further code change before release. Go-live itself is safe on the supplied facts, because the old version makes no supplier calls (task.md:44), so there are no counts to lose. Later restarts are a real exposure: one process restarted late in the busiest client's batch (after t=61, with calls still arriving) can grant up to 15 more in principle, above the 4-call margin under 120. Before release, name it as a residual with an owner and the rule "do not restart or deploy during that client's batch". Unplanned crashes stay uncovered; holding the limit across restarts would need persisted or shared counts, which I do not recommend on these facts.

One link to F-05: if a `lookup` rejection can exit the process (`./http` not shown, Assumed), supplier errors become a restart source for F-04. Check that before release; it is cheap. It does not change the priority.

## Registry
F-01 to F-05 keep the meaning of M-1 to M-5. One update: F-03's remedy from me is now 61_000, not 65_000. No new finding beyond that note on window length.
