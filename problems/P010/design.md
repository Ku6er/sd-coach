# P010 · Search suggestions review

[Requirements](README.md) · [Cost worksheet](../../costs.md)

## R1 · One possible design

Precompute top results for common prefixes. Replicate hot entries and swap a refreshed version atomically. Keep an indexed fallback for rare prefixes.

```mermaid
flowchart LR
    A["Search box"] --> B["Suggestion API"]
    B --> C["Prefix cache"]
    C --> D["Ranked index"]
```

The diagram follows the main flow from search box through suggestion api and prefix cache to ranked index. Arrows show logical dependencies or information flow.

## R2 · Stress case and retest

One prefix shard faces 6,000 reads per second. With a 2,000 per second limit use four balanced replicas for headroom. Replay the skew for a minute and check freshness and latency.

These are design predictions. Record actual observations separately. Recheck R1 after the change and explain any unmet target.

## Cost decision

Compare four hot replicas with replicating the entire index. Include ranking refresh writes and memory. Apply the linked worksheet to both providers for identical demand. State any missing inputs before quoting a total.
