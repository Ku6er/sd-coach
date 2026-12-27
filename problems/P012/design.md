# P012 · Background exports review

[Requirements](README.md) · [Cost worksheet](../../costs.md)

## R1 · One possible design

Normal demand needs 20 workers at saturation. Draining five extra jobs per second needs 30 live workers. Provision 31 for one loss under ideal timing. Key each result by job ID.

```mermaid
flowchart LR
    A["Requester"] --> B["Durable queue"]
    B --> C["Worker pool"]
    C --> D["Report store"]
```

The diagram follows the main flow from requester through durable queue and worker pool to report store. Arrows show logical dependencies or information flow.

## R2 · Stress case and retest

Acknowledge only after the result commits. Replay a crash after writing. Require one visible output. With 30 live workers the ideal drain is 180 seconds. Add headroom for retry overhead and retest.

These are design predictions. Record actual observations separately. Recheck R1 after the change and explain any unmet target.

## Cost decision

Compare 31 steady workers against a burst pool. Include retry operations and the cost of idle capacity. Apply the linked worksheet to both providers for identical demand. State any missing inputs before quoting a total.
