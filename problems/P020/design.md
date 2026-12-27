# P020 · Live analytics review

[Requirements](README.md) · [Cost worksheet](../../costs.md)

## R1 · One possible design

Group by tenant and event minute. Maintain a set of visitor IDs per window, update provisional views and finalize after the lateness bound. Enforce tenant access on reads.

```mermaid
flowchart LR
    A["Producers"] --> B["Event log"]
    B --> C["Window processors"]
    C --> D["Tenant dashboards"]
```

The diagram follows the main flow from producers through event log and window processors to tenant dashboards. Arrows show logical dependencies or information flow.

## R2 · Stress case and retest

Inject 150,000 late events from one minute plus duplicates. Compare final counts with a full replay and try another tenant account. Expect exact agreement and no cross-tenant rows.

These are design predictions. Record actual observations separately. Recheck R1 after the change and explain any unmet target.

## Cost decision

Three minutes of arrivals equal 9 million events. Compare raw retention with compact window state plus a bounded replay log. Include dashboard queries. Apply the linked worksheet to both providers for identical demand. State any missing inputs before quoting a total.
