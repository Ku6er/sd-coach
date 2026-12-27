# P015 · Concert booking review

[Requirements](README.md) · [Cost worksheet](../../costs.md)

## R1 · One possible design

Use conditional seat updates, unique confirmed bookings per seat and a stored result per purchase ID. Bound admission to tested write capacity.

```mermaid
flowchart LR
    A["Buyer"] --> B["Admission queue"]
    B --> C["Reservation service"]
    C --> D["Seat ledger"]
```

The diagram follows the main flow from buyer through admission queue and reservation service to seat ledger. Arrows show logical dependencies or information flow.

## R2 · Stress case and retest

Replay all purchase IDs during expiry. Count at most 100 distinct confirmed seats and check that a successful retry returns the same booking. Compare with an unsafe read then write.

These are design predictions. Record actual observations separately. Recheck R1 after the change and explain any unmet target.

## Cost decision

Compare 10,000 competing database writes with queued admission and early sold-out responses. Include queue charges and abandoned work. Apply the linked worksheet to both providers for identical demand. State any missing inputs before quoting a total.
