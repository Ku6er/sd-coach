# P006 · Library checkout review

[Requirements](README.md) · [Cost worksheet](../../costs.md)

## R1 · One possible design

Keep title and physical copy separate. Conditionally change available to loaned and create a loan in one transaction. Close by loan ID so an old return cannot end a later loan.

```mermaid
flowchart LR
    A["Desk"] --> B["Loan service"]
    B --> C["Copy state"]
    C --> D["Loan history"]
```

The diagram follows the main flow from desk through loan service and copy state to loan history. Arrows show logical dependencies or information flow.

## R2 · Stress case and retest

A counter alone loses ownership. Race two borrows and replay the first return after another checkout. Require one initial winner and one current borrower.

These are design predictions. Record actual observations separately. Recheck R1 after the change and explain any unmet target.

## Cost decision

Compare a scan of 500 copies per checkout with an indexed availability lookup plus one index update. Apply the linked worksheet to both providers for identical demand. State any missing inputs before quoting a total.
