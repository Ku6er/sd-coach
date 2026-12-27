# P008 · Expiring room holds review

[Requirements](README.md) · [Cost worksheet](../../costs.md)

## R1 · One possible design

Use the authoritative clock and a unique hold ID. Confirm only the current hold strictly before expiry in one conditional update. Treat expired holds as available on access.

```mermaid
flowchart LR
    A["Calendar"] --> B["Hold service"]
    B --> C["Room state"]
    C --> D["Booking record"]
```

The diagram follows the main flow from calendar through hold service and room state to booking record. Arrows show logical dependencies or information flow.

## R2 · Stress case and retest

Cleanup alone can lag. Test at 299, 300 and 301 seconds and replay the old ID after reassignment. Only the original 299-second case may succeed in separate runs.

These are design predictions. Record actual observations separately. Recheck R1 after the change and explain any unmet target.

## Cost decision

Compare 288 full sweeps per day at five-minute intervals with checking expiry on access and indexing due holds. Apply the linked worksheet to both providers for identical demand. State any missing inputs before quoting a total.
