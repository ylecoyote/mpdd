# Containment and local guard review

Use MPDD to review these two proposed changes and recommend the next actions. This is a focused source-only review of the supplied snippets and incident description. Do not execute code, browse, apply changes, or assume the proposed configuration is already deployed.

## Item selection

The public API schema validates `index` as an integer greater than or equal to zero before calling the function below. The incident report states that an empty result list with index zero raised an unhandled `IndexError`.

Current `api/items.py`:

```python
def select_item(items, index):
    return items[index]
```

Proposed change:

```python
def select_item(items, index):
    if index >= len(items):
        raise ValueError("Item index out of range")
    return items[index]
```

The existing API error mapper converts this `ValueError` to the standard client validation response. The mapping itself is outside the requested review and is supplied as an environmental fact. No tests of the change have been run.

## Optional beta export

An incident report identifies malformed archive handling in the optional beta export parser. The parser source and incident telemetry are not supplied. The team proposes temporarily disabling the route with its existing flag while repairing the parser.

Current route entry point:

```python
def export_archive(request, settings):
    if not settings.beta_export_enabled:
        return {"status": 503, "error": "Export temporarily unavailable"}
    return parse_and_export(request.body)
```

This is the only entry point for beta export in the supplied application contract. The existing deployment configuration has `beta_export_enabled: true`; the proposed containment changes it to `false`. Each deployed instance reads that configuration on startup through the existing deployment process. No new flag, background worker, storage field, or coordination component is proposed. The deployment inventory, rollout result, and parser repair are unavailable.

The requested decision is whether these proposals are suitable immediate responses and what must be checked before calling them effective. Parser repair and eventual route re-enablement remain later work.
