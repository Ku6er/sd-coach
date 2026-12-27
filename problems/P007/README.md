# P007 · Parking garage

[Session sequence](../../sessions.md) · [Assessment rubric](../../README.md)

## M2-03 · Initial design

**R1** — Allocate the smallest compatible free space for bikes, cars and vans.

Copies were interchangeable. Spaces have compatibility and priority rules. Separate allocation policy from state changes. State assumptions and a measurable success condition. Sketch the main flow and walk through a concrete input.

## M2-04 · Changed requirement

**R2** — Two entrances select the same last large space. Admit at most one van and keep small spaces usable.

A policy decision may go stale before commitment. Implement conditional assignment and a bounded retry. Show where the first design fails, change it and repeat the test. Compare the resource counts for AWS and Azure.

[Coach reference, diagram and stress case](design.md) · Open after attempting the problem.
