# P005 · Short links

[Session sequence](../../sessions.md) · [Assessment rubric](../../README.md)

## M1-05 · Initial design

**R1** — Issue short public links for 100,000 new destinations daily. Estimate a year of storage.

Public identifiers must be unique across all owners. Size a key space and sketch create and redirect APIs. State assumptions and a measurable success condition. Sketch the main flow and walk through a concrete input.

## M1-06 · Changed requirement

**R2** — Two clients request the same alias at once. Then redirects peak at 20 times average.

Concurrent claims and read load introduce two limits. Prove uniqueness and calculate peak requests per second. Show where the first design fails, change it and repeat the test. Compare the resource counts for AWS and Azure.

[Coach reference, diagram and stress case](design.md) · Open after attempting the problem.
