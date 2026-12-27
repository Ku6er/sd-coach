# P010 · Search suggestions

[Session sequence](../../sessions.md) · [Assessment rubric](../../README.md)

## M3-03 · Initial design

**R1** — Return five prefix matches from a million product names within 100 ms at the 95th percentile.

Lookups now match many records and require ranking. Contrast prefix indexes with scanning and define a latency test. State assumptions and a measurable success condition. Sketch the main flow and walk through a concrete input.

## M3-04 · Changed requirement

**R2** — One prefix gets 60% of 10,000 requests per second. Update rankings within one minute.

Popularity is uneven and results keep changing. Choose partitions, replicas and a refresh interval. Show where the first design fails, change it and repeat the test. Compare the resource counts for AWS and Azure.

[Coach reference, diagram and stress case](design.md) · Open after attempting the problem.
