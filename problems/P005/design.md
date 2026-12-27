# P005 · Short links review

[Requirements](README.md) · [Cost worksheet](../../costs.md)

## R1 · One possible design

Use a unique alias constraint and insert atomically. Return a conflict on a taken custom name. At 200 bytes each, 36.5 million rows take 7.3 GB before indexes.

```mermaid
flowchart LR
    A["Visitor"] --> B["Redirect API"]
    B --> C["Alias index"]
    C --> D["Destination"]
```

The diagram follows the main flow from visitor through redirect api and alias index to destination. Arrows show logical dependencies or information flow.

## R2 · Stress case and retest

A check followed by an unprotected insert races. Interleave both claims and require one success. At 8.64 million daily reads, retest at 2,000 reads per second against measured capacity.

These are design predictions. Record actual observations separately. Recheck R1 after the change and explain any unmet target.

## Cost decision

Compute the monthly cost of 259.2 million reads over 30 days. Compare always-on peak capacity with scaling for the daily burst. Apply the linked worksheet to both providers for identical demand. State any missing inputs before quoting a total.
