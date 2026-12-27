# P017 · Regional inventory review

[Requirements](README.md) · [Cost worksheet](../../costs.md)

## R1 · One possible design

Grant disjoint rights of 600 and 400 before disconnection. Only transfer rights through a durable coordinated handoff while connected.

```mermaid
flowchart LR
    A["Storefront"] --> B["Regional allocator"]
    B --> C["Quota ledger"]
    C --> D["Reconciliation"]
```

The diagram follows the main flow from storefront through regional allocator and quota ledger to reconciliation. Arrows show logical dependencies or information flow.

## R2 · Stress case and retest

Disconnect both regions and demand 800 each. Cap sales at 600 and 400. Reconnect and replay transfers twice. Verify sold plus unspent equals 1,000 without duplication.

These are design predictions. Record actual observations separately. Recheck R1 after the change and explain any unmet target.

## Cost decision

Price two regional deployments, replicated writes and transfer. Include the business cost of refusing 200 local orders in A. Apply the linked worksheet to both providers for identical demand. State any missing inputs before quoting a total.
