# P013 · Notification delivery

[Session sequence](../../sessions.md) · [Assessment rubric](../../README.md)

## M4-03 · Initial design

**R1** — Send account alerts by email and SMS with independent delivery status.

An external provider can accept work while the local worker times out. Define per-channel state and retry limits. State assumptions and a measurable success condition. Sketch the main flow and walk through a concrete input.

## M4-04 · Changed requirement

**R2** — SMS fails for ten minutes at 50 alerts per second. Keep email flowing and clear SMS within ten more minutes.

One dependency can block healthy work and amplify costs. Isolate queues, throttle retries and handle uncertain outcomes. Show where the first design fails, change it and repeat the test. Compare the resource counts for AWS and Azure.

[Coach reference, diagram and stress case](design.md) · Open after attempting the problem.
