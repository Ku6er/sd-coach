# P006 · Library checkout

[Session sequence](../../sessions.md) · [Assessment rubric](../../README.md)

## M2-01 · Initial design

**R1** — A library has three copies of a title. Design borrow and return operations for each copy.

A unique ID now moves through legal states over time. Draw objects, methods and valid transitions. State assumptions and a measurable success condition. Sketch the main flow and walk through a concrete input.

## M2-02 · Changed requirement

**R2** — Two readers claim the last copy. A return is then submitted twice.

Concurrency must preserve the lifecycle across repeated commands. Write pseudocode and tests for one active loan per copy. Show where the first design fails, change it and repeat the test. Compare the resource counts for AWS and Azure.

[Coach reference, diagram and stress case](design.md) · Open after attempting the problem.
