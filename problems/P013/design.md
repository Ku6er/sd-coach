# P013 · Notification delivery review

[Requirements](README.md) · [Cost worksheet](../../costs.md)

## R1 · One possible design

Use a delivery ID per event and channel. Query uncertain results or use provider deduplication. Without either, expose uncertainty and agree on duplicate risk.

```mermaid
flowchart LR
    A["Event"] --> B["Channel router"]
    B --> C["Separate queues"]
    C --> D["Delivery providers"]
```

The diagram follows the main flow from event through channel router and separate queues to delivery providers. Arrows show logical dependencies or information flow.

## R2 · Stress case and retest

A single blocked queue delays email. Simulate 30,000 pending SMS messages and continuing arrivals. At 100 sends per second the ideal drain is 600 seconds. Verify email delay separately.

These are design predictions. Record actual observations separately. Recheck R1 after the change and explain any unmet target.

## Cost decision

Price 30,000 delayed sends and compare one retry per message with five. Count provider charges separately from queue operations. Apply the linked worksheet to both providers for identical demand. State any missing inputs before quoting a total.
