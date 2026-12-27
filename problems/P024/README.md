# P024 · Shared delivery platform

[Session sequence](../../sessions.md) · [Assessment rubric](../../README.md)

## M8-01 · Initial design

**R1** — Move three teams with different retry rules onto one notification platform without changing their clients.

The previous delivery design now has several owners and compatibility contracts. Define service boundaries, adapters and team responsibilities. State assumptions and a measurable success condition. Sketch the main flow and walk through a concrete input.

## M8-02 · Changed requirement

**R2** — One team rolls back while the others continue. Prevent duplicate external sends.

Old and new implementations coexist during migration. Specify per-team cutover, observability and rollback triggers. Show where the first design fails, change it and repeat the test. Compare the resource counts for AWS and Azure.

[Coach reference, diagram and stress case](design.md) · Open after attempting the problem.
