# P025 · Regional platform migration review

[Requirements](README.md) · [Cost worksheet](../../costs.md)

## R1 · One possible design

Backfill history then replay changes. Require durable cross-region confirmation before acknowledging during migration. Fence the old writer before promoting the standby. Pause acknowledgments if safety cannot be proven.

```mermaid
flowchart LR
    A["Regional ingress"] --> B["Active owner"]
    B --> C["Replicated ledger"]
    C --> D["Standby dispatcher"]
```

The diagram follows the main flow from regional ingress through active owner and replicated ledger to standby dispatcher. Arrows show logical dependencies or information flow.

## R2 · Stress case and retest

Fail the owner at 50% cutover. Compare accepted IDs with the recovered ledger, time recovery and verify one dispatcher. If fencing fails, stop and report the missed time target.

These are design predictions. Record actual observations separately. Recheck R1 after the change and explain any unmet target.

## Cost decision

Compare temporary dual writes and inter-region traffic with a warm standby. Estimate cost per protected event and include migration overlap. Apply the linked worksheet to both providers for identical demand. State any missing inputs before quoting a total.
