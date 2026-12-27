# P014 · Group chat

[Session sequence](../../sessions.md) · [Assessment rubric](../../README.md)

## M4-05 · Initial design

**R1** — Deliver messages in order within a room to 100 connected users.

Unlike independent alerts, recipients must agree on ordering. Explain persistent connections, sequence numbers and history. State assumptions and a measurable success condition. Sketch the main flow and walk through a concrete input.

## M4-06 · Changed requirement

**R2** — A phone disconnects for 200 messages and receives duplicates on reconnect. Recover without gaps.

Live traffic overlaps historical replay. Design a resume cursor and a gap test. Show where the first design fails, change it and repeat the test. Compare the resource counts for AWS and Azure.

[Coach reference, diagram and stress case](design.md) · Open after attempting the problem.
