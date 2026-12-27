# P002 · Photo upload review

[Requirements](README.md) · [Cost worksheet](../../costs.md)

## R1 · One possible design

A single request takes at least 4 seconds. Negotiate a longer deadline or reduce the payload. Store numbered 1 MB chunks and publish only after verifying all four.

```mermaid
flowchart LR
    A["Phone"] --> B["Upload API"]
    B --> C["Chunk store"]
    C --> D["Manifest"]
```

The diagram follows the main flow from phone through upload api and chunk store to manifest. Arrows show logical dependencies or information flow.

## R2 · Stress case and retest

Restarting from zero repeats 3 MB. Drop after chunk three and send the final chunk, lose its acknowledgment and retry it once. Expect one visible photo and no duplicate bytes in the final object.

These are design predictions. Record actual observations separately. Recheck R1 after the change and explain any unmet target.

## Cost decision

Chunking adds write requests but reduces repeated transfer. Compare four chunk writes plus finalization with one large write. Apply the linked worksheet to both providers for identical demand. State any missing inputs before quoting a total.
