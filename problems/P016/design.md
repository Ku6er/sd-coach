# P016 · Payment reconciliation review

[Requirements](README.md) · [Cost worksheet](../../costs.md)

## R1 · One possible design

Persist a payment ID before calling the provider. Reuse its idempotency key. Reconcile pending entries against settlement records and compensate if the seat is unavailable.

```mermaid
flowchart LR
    A["Checkout"] --> B["Payment coordinator"]
    B --> C["Provider"]
    C --> D["Settlement report"]
```

The diagram follows the main flow from checkout through payment coordinator and provider to settlement report. Arrows show logical dependencies or information flow.

## R2 · Stress case and retest

Drop callbacks for 100 captures. After reconciliation require one charge per ID and either a ticket or a tracked refund. Retry a refund callback twice.

These are design predictions. Record actual observations separately. Recheck R1 after the change and explain any unmet target.

## Cost decision

Compare polling 100 payments every minute for an hour with one bulk report and exception queries. Include provider and storage charges. Apply the linked worksheet to both providers for identical demand. State any missing inputs before quoting a total.
