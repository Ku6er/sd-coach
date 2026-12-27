# P008 · Expiring room holds

[Session sequence](../../sessions.md) · [Assessment rubric](../../README.md)

## M2-05 · Initial design

**R1** — Hold a meeting room for five minutes before confirmation.

An allocation can expire without any explicit release. Model a clock, hold identity and expiry transitions. State assumptions and a measurable success condition. Sketch the main flow and walk through a concrete input.

## M2-06 · Changed requirement

**R2** — A delayed confirmation for an old hold arrives after reassignment. Reject it even if cleanup is late.

Time and identity must agree during a race. Test exact time boundaries with a controllable clock. Show where the first design fails, change it and repeat the test. Compare the resource counts for AWS and Azure.

[Coach reference, diagram and stress case](design.md) · Open after attempting the problem.
