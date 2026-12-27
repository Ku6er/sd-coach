# P020 · Live analytics

[Session sequence](../../sessions.md) · [Assessment rubric](../../README.md)

## M6-05 · Initial design

**R1** — Count unique visitors per minute from 50,000 events per second across 100 tenants.

One document stream becomes many streams with independent clocks and privacy boundaries. Partition by tenant, define event time and size state. State assumptions and a measurable success condition. Sketch the main flow and walk through a concrete input.

## M6-06 · Changed requirement

**R2** — Five percent arrive up to two minutes late. Publish a provisional count in 10 seconds and a final count three minutes after window close.

Completeness competes with freshness, memory and cost. Design corrections, retention and a tenant-safe dashboard. Show where the first design fails, change it and repeat the test. Compare the resource counts for AWS and Azure.

[Coach reference, diagram and stress case](design.md) · Open after attempting the problem.
