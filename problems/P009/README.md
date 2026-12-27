# P009 · Image delivery

[Session sequence](../../sessions.md) · [Assessment rubric](../../README.md)

## M3-01 · Initial design

**R1** — Serve 1 MB thumbnails at 1,000 reads per second. Origin capacity is 200 reads per second.

A correct service can still collapse under heavy reads. Calculate the minimum cache hit rate and transfer volume. State assumptions and a measurable success condition. Sketch the main flow and walk through a concrete input.

## M3-02 · Changed requirement

**R2** — A popular image changes. Serve the new version within 30 seconds without overwhelming the origin.

Freshness now competes with cache efficiency. Trace invalidation, cold misses and request coalescing. Show where the first design fails, change it and repeat the test. Compare the resource counts for AWS and Azure.

[Coach reference, diagram and stress case](design.md) · Open after attempting the problem.
