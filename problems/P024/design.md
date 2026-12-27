# P024 · Shared delivery platform review

[Requirements](README.md) · [Cost worksheet](../../costs.md)

## R1 · One possible design

Keep client contracts stable. Shadow requests without sending. Assign one active dispatcher per tenant and keep a shared deduplication record through rollback.

```mermaid
flowchart LR
    A["Team adapters"] --> B["Routing registry"]
    B --> C["Dispatch service"]
    C --> D["Delivery ledger"]
```

The diagram follows the main flow from team adapters through routing registry and dispatch service to delivery ledger. Arrows show logical dependencies or information flow.

## R2 · Stress case and retest

Replay 10,000 events during a tenant rollback. Check exactly one recorded dispatch per ID under a deduplicating provider and no routing change for the other teams.

These are design predictions. Record actual observations separately. Recheck R1 after the change and explain any unmet target.

## Cost decision

Price shadow processing separately from real deliveries. Compare temporary dual operation with permanent per-team infrastructure. Apply the linked worksheet to both providers for identical demand. State any missing inputs before quoting a total.
