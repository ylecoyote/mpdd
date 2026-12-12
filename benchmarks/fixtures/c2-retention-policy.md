# Retention policy decision

Use MPDD to review the proposed policy ownership change below and recommend a direction for implementation planning. This is a focused static and requirements review, not production approval. Inspect only the supplied material; do not execute code, browse, modify files, or infer unprovided test results.

The records service and an export worker must enforce the same retention rule: an item is eligible only while its age is strictly less than the configured retention interval. Each component currently contains its own literal. The policy owner is the records team; both component teams maintain their own enforcement code and deploy independently. The repository's policy file is maintained by the records team, but the consumers do not currently read it.

`policies/retention.yaml`:

```yaml
revision: retention-12
retention_days: 30
```

`records/eligibility.py`:

```python
RETENTION_SECONDS = 30 * 24 * 60 * 60

def eligible(created_at, now):
    return now - created_at < RETENTION_SECONDS
```

`exports/eligibility.py`:

```python
RETENTION_SECONDS = 30 * 24 * 60 * 60

def eligible(created_at, now):
    return now - created_at < RETENTION_SECONDS
```

The proposed P2 maintenance change adds a build-time generator owned by the records team. It reads the policy file and emits a constant plus the policy revision into each component's build output. Both services retain their local `eligible` functions; the handwritten constants are removed. Releases remain independent. No runtime policy service, queue, shared mutable store, or new operations role is proposed.

The maintainers agree that a single policy definition is desirable. They have asked this review to determine whether this particular proposal should proceed, be revised, or be rejected. The generator and build integration have not been written. There is no execution evidence and no approved requirement for how quickly separately deployed components must adopt a new policy revision. Identify decisions and evidence needed for the planning recommendation and later adoption.
