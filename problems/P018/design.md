# P018 · Offline file sync review

[Requirements](README.md) · [Cost worksheet](../../costs.md)

## R1 · One possible design

Track parent versions and upload missing blocks first. Publish a new manifest conditionally. Preserve divergent versions until the owner resolves them.

```mermaid
flowchart LR
    A["Laptop"] --> B["Sync API"]
    B --> C["Version manifest"]
    C --> D["Block store"]
```

The diagram follows the main flow from laptop through sync api and version manifest to block store. Arrows show logical dependencies or information flow.

## R2 · Stress case and retest

Disconnect after a block upload. Retry and check both edits remain reachable after concurrent publication. Reuse uploaded blocks and measure repeated bytes.

These are design predictions. Record actual observations separately. Recheck R1 after the change and explain any unmet target.

## Cost decision

Compare two full uploads totaling 200 MB with two changed blocks totaling 2 MB plus manifests and extra requests. Apply the linked worksheet to both providers for identical demand. State any missing inputs before quoting a total.
