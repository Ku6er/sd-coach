# P022 · Architecture rehearsal review

[Requirements](README.md) · [Cost worksheet](../../costs.md)

## R1 · One possible design

Issue one active lease per bike. Require a valid lease to unlock. Disable new rentals at isolated stations and persist signed-in returns locally for later reconciliation.

```mermaid
flowchart LR
    A["Rider"] --> B["Rental API"]
    B --> C["Lease ledger"]
    C --> D["Station controller"]
```

The diagram follows the main flow from rider through rental api and lease ledger to station controller. Arrows show logical dependencies or information flow.

## R2 · Stress case and retest

Disconnect ten stations for five minutes. Retry conflicting reservations and replay returns. Verify one active lease per bike and one recorded return per ride.

These are design predictions. Record actual observations separately. Recheck R1 after the change and explain any unmet target.

## Cost decision

Compare continuous station traffic with periodic heartbeats plus on-demand checks. Include unavailable rental minutes. Apply the linked worksheet to both providers for identical demand. State any missing inputs before quoting a total.
