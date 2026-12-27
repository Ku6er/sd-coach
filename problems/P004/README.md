# P004 · Shared shopping list

[Session sequence](../../sessions.md) · [Assessment rubric](../../README.md)

## M1-03 · Initial design

**R1** — Let an owner invite two editors and one viewer. Only editors and the owner may change items.

Multiple people now share the same record with different rights. Model membership and authorize each operation. State assumptions and a measurable success condition. Sketch the main flow and walk through a concrete input.

## M1-04 · Changed requirement

**R2** — Revoke one editor while their browser stays open. Reject every edit begun after revocation commits.

A previously valid permission expires. Trace stale permissions and define a transaction boundary. Show where the first design fails, change it and repeat the test. Compare the resource counts for AWS and Azure.

[Coach reference, diagram and stress case](design.md) · Open after attempting the problem.
