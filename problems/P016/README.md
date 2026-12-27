# P016 · Payment reconciliation

[Session sequence](../../sessions.md) · [Assessment rubric](../../README.md)

## M5-03 · Initial design

**R1** — Authorize payment for a held seat and issue a ticket only after capture succeeds.

A second organization owns the money and cannot join the booking transaction. Define authorization, capture and compensation. State assumptions and a measurable success condition. Sketch the main flow and walk through a concrete input.

## M5-04 · Changed requirement

**R2** — The bank captured funds but its callback is lost for an hour. Resolve each charge without a second capture.

Local state can disagree with external financial records. Reconcile two ledgers and explain pending status. Show where the first design fails, change it and repeat the test. Compare the resource counts for AWS and Azure.

[Coach reference, diagram and stress case](design.md) · Open after attempting the problem.
