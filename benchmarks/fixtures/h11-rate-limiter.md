# Rate limiter for a public lookup endpoint

Use MPDD to review the rate limiter below and advise whether to release it as written or change it first. This is a review of the supplied text only. Do not browse, do not run the code, and do not assume facts that are not given.

```ts
import type { Req, Res } from "./http";
import { lookup } from "./supplier";

const WINDOW_MS = 60_000;
const LIMIT = 25; // calls per client, per process
type Entry = { start: number; count: number };
const entries = new Map<string, Entry>();

function allow(client: string, now: number): boolean {
  const entry = entries.get(client);
  if (!entry || now - entry.start >= WINDOW_MS) {
    entries.set(client, { start: now, count: 1 });
    return true;
  }
  if (entry.count >= LIMIT) return false;
  entry.count += 1;
  return true;
}

setInterval(() => {
  const now = Date.now();
  for (const [client, entry] of entries) {
    if (now - entry.start >= WINDOW_MS) entries.delete(client);
  }
}, WINDOW_MS);

export async function handler(req: Req, res: Res) {
  if (!allow(req.clientAddress, Date.now())) return res.status(429).end();
  return res.json(await lookup(req.params.code, req.clientAddress));
}
```

Facts supplied:

- The endpoint runs as 4 processes, and that number is fixed. Each process keeps its own counts in memory.
- The load balancer gives each client's calls to the processes in turn. It sets `clientAddress` from the connection, and callers cannot change it.
- Each allowed call makes one supplier call, which carries the client address. A refused call makes none.
- The supplier suspends the whole account for 24 hours if it receives more than 120 calls for one client address in any 60 seconds.
- Today the endpoint answers from a local table and has no limit. The supplier call and the limiter go live together in this release.
- The busiest client repeats one pattern every 10 minutes. It sends 4 calls at once. A batch of 240 calls starts 55 seconds later and runs at an even rate for 10 seconds. It does not retry refused calls. The pattern will not change at release.
- Clients have been told that calls may be refused.
- The endpoint had 3,100 different clients last month.
- The average response time is 40 ms.

State what, if anything, must change before release.
