# P019 · Collaborative editor

[Session sequence](../../sessions.md) · [Assessment rubric](../../README.md)

## M6-03 · Initial design

**R1** — Three authors edit the same paragraph live. All clients must converge after delivery.

Conflict copies interrupt active collaboration. Edits need a shared interpretation. Specify insertion order and how edits are rebased. State assumptions and a measurable success condition. Sketch the main flow and walk through a concrete input.

## M6-04 · Changed requirement

**R2** — One editor reconnects with 50 offline edits after another deleted the paragraph.

Old operations may refer to missing content. Define conflict semantics and test replay determinism. Show where the first design fails, change it and repeat the test. Compare the resource counts for AWS and Azure.

[Coach reference, diagram and stress case](design.md) · Open after attempting the problem.
