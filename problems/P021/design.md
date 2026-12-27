# P021 · Detailed design rehearsal review

[Requirements](README.md) · [Cost worksheet](../../costs.md)

## R1 · One possible design

Reserve a compartment atomically, consume a pickup code once and place uncertain doors in a pending state until sensor or operator verification.

```mermaid
flowchart LR
    A["Kiosk"] --> B["Locker controller"]
    B --> C["Compartment ledger"]
    C --> D["Door sensor"]
```

The diagram follows the main flow from kiosk through locker controller and compartment ledger to door sensor. Arrows show logical dependencies or information flow.

## R2 · Stress case and retest

Submit the code twice and lose the sensor acknowledgment. Require at most one unlock command and no automatic reassignment. Reconcile and verify safe release.

These are design predictions. Record actual observations separately. Recheck R1 after the change and explain any unmet target.

## Cost decision

Compare polling every locker with sensor events and periodic audits. Count network messages and operator interventions. Apply the linked worksheet to both providers for identical demand. State any missing inputs before quoting a total.
