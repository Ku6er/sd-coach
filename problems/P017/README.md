# P017 · Regional inventory

[Session sequence](../../sessions.md) · [Assessment rubric](../../README.md)

## M5-05 · Initial design

**R1** — Sell 1,000 units from two regions. Continue local sales during a network outage.

There are now two active decision makers that cannot always communicate. Explain consistency versus availability and partition stock. State assumptions and a measurable success condition. Sketch the main flow and walk through a concrete input.

## M5-06 · Changed requirement

**R2** — Region A needs 800 units but owns 600 during a partition. Prevent overselling and account for declined demand.

Spare global capacity may be unreachable. Defend bounded local quotas and safe recovery. Show where the first design fails, change it and repeat the test. Compare the resource counts for AWS and Azure.

[Coach reference, diagram and stress case](design.md) · Open after attempting the problem.
