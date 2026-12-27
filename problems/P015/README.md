# P015 · Concert booking

[Session sequence](../../sessions.md) · [Assessment rubric](../../README.md)

## M5-01 · Initial design

**R1** — Protect 100 seats during 10,000 simultaneous purchase attempts. Give each buyer a stable result.

Ordering messages is insufficient when each accepted request consumes scarce stock. Combine admission control with atomic reservations. State assumptions and a measurable success condition. Sketch the main flow and walk through a concrete input.

## M5-02 · Changed requirement

**R2** — One buyer retries after a lost reply while a hold expires. Never sell a seat twice.

A timeout makes the outcome ambiguous across services. Trace a retry through a durable booking state machine. Show where the first design fails, change it and repeat the test. Compare the resource counts for AWS and Azure.

[Coach reference, diagram and stress case](design.md) · Open after attempting the problem.
