# P002 · Photo upload

[Session sequence](../../sessions.md) · [Assessment rubric](../../README.md)

## M0-03 · Initial design

**R1** — Upload a 4 MB photo over a 1 MB/s link. Can it finish in 3 seconds?

The note was tiny. Transfer time now dominates. Separate transfer time from server latency. State assumptions and a measurable success condition. Sketch the main flow and walk through a concrete input.

## M0-04 · Changed requirement

**R2** — The connection drops after 3 MB. Finish with at most 1 MB of retransmitted data.

The server must remember partial progress. Draw a resumable transfer and distinguish temporary from published data. Show where the first design fails, change it and repeat the test. Compare the resource counts for AWS and Azure.

[Coach reference, diagram and stress case](design.md) · Open after attempting the problem.
