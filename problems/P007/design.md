# P007 · Parking garage review

[Requirements](README.md) · [Cost worksheet](../../costs.md)

## R1 · One possible design

Filter compatible spaces, rank by size and claim atomically. Issue the ticket with the claim. On conflict, reselect once then report unavailable.

```mermaid
flowchart LR
    A["Gate"] --> B["Allocation policy"]
    B --> C["Space registry"]
    C --> D["Ticket"]
```

The diagram follows the main flow from gate through allocation policy and space registry to ticket. Arrows show logical dependencies or information flow.

## R2 · Stress case and retest

A read then write can issue two tickets. Race two gates for one large space, then admit a bike into a small space. Count one van ticket and one bike ticket.

These are design predictions. Record actual observations separately. Recheck R1 after the change and explain any unmet target.

## Cost decision

Compare polling 100 spaces per arrival with maintaining three free-space indexes. Include index writes when cars leave. Apply the linked worksheet to both providers for identical demand. State any missing inputs before quoting a total.
