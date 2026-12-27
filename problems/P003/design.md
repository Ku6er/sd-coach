# P003 · Personal photo library review

[Requirements](README.md) · [Cost worksheet](../../costs.md)

## R1 · One possible design

Order by creation time then unique ID. Use an index starting with owner. Pass the last time and ID as a cursor. Restrict both pages to the authenticated owner.

```mermaid
flowchart LR
    A["Browser"] --> B["Library API"]
    B --> C["Owner index"]
    C --> D["Photo metadata"]
```

The diagram follows the main flow from browser through library api and owner index to photo metadata. Arrows show logical dependencies or information flow.

## R2 · Stress case and retest

Offset pagination repeats a row after insertion. Insert one newer photo and two equal timestamps. Check that the first 40 original IDs appear once with the cursor.

These are design predictions. Record actual observations separately. Recheck R1 after the change and explain any unmet target.

## Cost decision

At 200 bytes per row, 10,000 rows occupy 2 MB before indexes. Compare the extra index storage and write work with repeated full scans. Apply the linked worksheet to both providers for identical demand. State any missing inputs before quoting a total.
