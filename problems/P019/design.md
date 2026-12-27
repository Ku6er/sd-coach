# P019 · Collaborative editor review

[Requirements](README.md) · [Cost worksheet](../../costs.md)

## R1 · One possible design

Sequence operations centrally and use stable character IDs. Break concurrent insertion ties deterministically. Preserve edits to deleted content in a visible recovery draft.

```mermaid
flowchart LR
    A["Editor"] --> B["Collaboration service"]
    B --> C["Ordered edit log"]
    C --> D["Document snapshot"]
```

The diagram follows the main flow from editor through collaboration service and ordered edit log to document snapshot. Arrows show logical dependencies or information flow.

## R2 · Stress case and retest

Deliver the same operations in different orders with duplicates. Replay by sequence from a common snapshot. Compare final text and recovery drafts across all clients.

These are design predictions. Record actual observations separately. Recheck R1 after the change and explain any unmet target.

## Cost decision

Compare storing full text per keystroke with an operation log plus periodic snapshots. Include replay time and snapshot writes. Apply the linked worksheet to both providers for identical demand. State any missing inputs before quoting a total.
