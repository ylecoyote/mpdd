# Event sourcing and queue adoption

Use MPDD to advise whether six engineers should adopt event sourcing plus four durable queues to replace three synchronous calls. This is a requirements-only review.

Observed inputs:

- 120 requests/second average.
- 800 requests/second for 60 seconds, totaling 48,000 requests.
- Completed-work p99 budget of 250 ms.
- Downstream marginal p99s of 35, 45, and 60 ms.
- Single-writer database at 70% CPU during peak.
- No additional headcount.
- Thirty-day rollback required.
- Exactly-once external effects unavailable.
- No queue benchmarks, failure injection, or queue telemetry.
