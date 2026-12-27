# P018 · Offline file sync

[Session sequence](../../sessions.md) · [Assessment rubric](../../README.md)

## M6-01 · Initial design

**R1** — Two laptops edit the same 100 MB file offline. Preserve both edits on reconnection.

Unlike stock quotas, arbitrary content cannot be divided in advance. Use version history, conflict copies and chunk manifests. State assumptions and a measurable success condition. Sketch the main flow and walk through a concrete input.

## M6-02 · Changed requirement

**R2** — Each laptop changes a different 1 MB block. Resume a failed upload with at most one extra block.

Conflict handling must now be bandwidth efficient. Explain content comparison and atomic publication. Show where the first design fails, change it and repeat the test. Compare the resource counts for AWS and Azure.

[Coach reference, diagram and stress case](design.md) · Open after attempting the problem.
