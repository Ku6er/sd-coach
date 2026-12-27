# P023 · Architecture under overload review

[Requirements](README.md) · [Cost worksheet](../../costs.md)

## R1 · One possible design

Deduplicate by incident and recipient. Budget at least 3,334 successful deliveries per second on average. Track confirmed deliveries separately from attempts.

```mermaid
flowchart LR
    A["Incident desk"] --> B["Audience resolver"]
    B --> C["Priority queues"]
    C --> D["Delivery providers"]
```

The diagram follows the main flow from incident desk through audience resolver and priority queues to delivery providers. Arrows show logical dependencies or information flow.

## R2 · Stress case and retest

After 1.2 million confirmations in 300 seconds, 800,000 remain. At 2,000 per second the fallback misses by 100 seconds. Retest with 3,000 per second and verify recipient coverage.

These are design predictions. Record actual observations separately. Recheck R1 after the change and explain any unmet target.

## Cost decision

Compare reserved backup throughput with paying for burst deliveries. Include failed attempts, duplicate suppression and provider fees. Apply the linked worksheet to both providers for identical demand. State any missing inputs before quoting a total.
