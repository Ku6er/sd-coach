# P009 · Image delivery review

[Requirements](README.md) · [Cost worksheet](../../costs.md)

## R1 · One possible design

At least 80% hits are needed at steady load. Use versioned paths with a short-lived version pointer and combine simultaneous misses for one key.

```mermaid
flowchart LR
    A["Reader"] --> B["Edge cache"]
    B --> C["Origin"]
    C --> D["Image store"]
```

The diagram follows the main flow from reader through edge cache and origin to image store. Arrows show logical dependencies or information flow.

## R2 · Stress case and retest

Expire a hot entry with 500 readers. One coordinated fetch per cache group limits the surge. Check total origin requests stay under 200 per second and time the change propagation.

These are design predictions. Record actual observations separately. Recheck R1 after the change and explain any unmet target.

## Cost decision

At 90% hits, origin traffic falls to 100 MB per second. Compare origin transfer saved against edge delivery and request fees. Apply the linked worksheet to both providers for identical demand. State any missing inputs before quoting a total.
