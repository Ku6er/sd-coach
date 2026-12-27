# P012 · Background exports

[Session sequence](../../sessions.md) · [Assessment rubric](../../README.md)

## M4-01 · Initial design

**R1** — Run 600 report jobs per minute. Each occupies one worker for two seconds.

Feed updates become durable jobs that must survive worker crashes. Calculate service capacity and explain queue acknowledgments. State assumptions and a measurable success condition. Sketch the main flow and walk through a concrete input.

## M4-02 · Changed requirement

**R2** — A burst of 900 jobs arrives above normal traffic. Drain it in three minutes even if a worker dies.

The system needs spare capacity and safe retries. Estimate backlog recovery and design idempotent output. Show where the first design fails, change it and repeat the test. Compare the resource counts for AWS and Azure.

[Coach reference, diagram and stress case](design.md) · Open after attempting the problem.
