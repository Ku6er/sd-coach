# P011 · Follower feed

[Session sequence](../../sessions.md) · [Assessment rubric](../../README.md)

## M3-05 · Initial design

**R1** — Show the newest 20 posts from accounts a reader follows.

Each result now depends on a different set of sources per reader. Compare assembling on read with copying on write. State assumptions and a measurable success condition. Sketch the main flow and walk through a concrete input.

## M3-06 · Changed requirement

**R2** — One author has 5 million followers. Make a post visible within 10 seconds at 50,000 inbox writes per second.

One write can trigger millions of downstream writes. Quantify write amplification and defend a hybrid feed. Show where the first design fails, change it and repeat the test. Compare the resource counts for AWS and Azure.

[Coach reference, diagram and stress case](design.md) · Open after attempting the problem.
