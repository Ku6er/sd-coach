# P025 · Regional platform migration

[Session sequence](../../sessions.md) · [Assessment rubric](../../README.md)

## M8-03 · Initial design

**R1** — Move the shared delivery platform and its history to two regions without losing acknowledged events.

A routing rollback must now preserve distributed state and data ownership. Design backfill, change capture, cutover gates and ownership transfer. State assumptions and a measurable success condition. Sketch the main flow and walk through a concrete input.

## M8-04 · Changed requirement

**R2** — A region fails mid-cutover. Restore service within 15 minutes with no acknowledged event lost and report the extra cost.

Recovery, budget and migration safety must hold simultaneously. Defend a staged plan with measurable go or stop criteria. Show where the first design fails, change it and repeat the test. Compare the resource counts for AWS and Azure.

[Coach reference, diagram and stress case](design.md) · Open after attempting the problem.
