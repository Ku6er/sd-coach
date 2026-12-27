# P004 · Shared shopping list review

[Requirements](README.md) · [Cost worksheet](../../costs.md)

## R1 · One possible design

Store membership by list and account. Check the current role and update within one transaction against authoritative data.

```mermaid
flowchart LR
    A["Browser"] --> B["List API"]
    B --> C["Membership check"]
    C --> D["List rows"]
```

The diagram follows the main flow from browser through list api and membership check to list rows. Arrows show logical dependencies or information flow.

## R2 · Stress case and retest

A role copied into the browser survives removal. Replay an old request after revocation and check for zero modified rows. Verify a remaining editor can still edit.

These are design predictions. Record actual observations separately. Recheck R1 after the change and explain any unmet target.

## Cost decision

One membership lookup per edit adds 50,000 reads for 50,000 edits. Compare an indexed check with maintaining invalidation for cached roles. Apply the linked worksheet to both providers for identical demand. State any missing inputs before quoting a total.
