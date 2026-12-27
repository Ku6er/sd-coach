# P003 · Personal photo library

[Session sequence](../../sessions.md) · [Assessment rubric](../../README.md)

## M1-01 · Initial design

**R1** — List the newest 20 of 10,000 photos owned by one account.

A completed upload must now be searchable among many records. Define an HTTP endpoint, SQL keys and a sorting index. State assumptions and a measurable success condition. Sketch the main flow and walk through a concrete input.

## M1-02 · Changed requirement

**R2** — A new upload arrives between pages. Return the next 20 original rows without duplicates.

Positions move during pagination. Explain stable ordering and estimate metadata storage. Show where the first design fails, change it and repeat the test. Compare the resource counts for AWS and Azure.

[Coach reference, diagram and stress case](design.md) · Open after attempting the problem.
