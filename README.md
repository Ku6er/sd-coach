# System design trainer

This is a coach-led curriculum. Give a human or AI coach this directory and ask to start at M0. The [50-session traditional design sequence](sessions.md) covers 25 problem pairs with prompts and coach references. M0-01 includes a fully scripted lesson. Use the timing guide below for the others. A learner needs no previous session history.

## Levels of responsibility

Titles differ across companies. Use these examples to calibrate the depth of a design conversation about a ticket service.

| Role | Typical scope | Example of reasoning |
| --- | --- | --- |
| Junior | A defined task with guidance | Trace the request that displays available seats and handle invalid input. |
| Mid-level | A feature or service independently | Define reservation APIs, data and transactions so two customers cannot reserve the same seat. |
| Senior | An ambiguous system from requirements through operation | Handle a concert rush, expired holds and payment timeouts. Defend the trade-off between availability and overselling. |
| Staff | Multiple systems and teams | Plan how inventory, checkout and partner teams can adopt a shared reservation contract without interrupting sales. |
| Principal and above | Technical direction across an organization | Decide which markets should share a booking platform, where local needs justify differences and how to measure the transition. |

Interview skill alone cannot establish job seniority. The first goal is senior-level design performance, followed by staff-level practice.

## Milestones

Each row may need many 45-minute sessions. Teach prerequisites in order. Add one difficulty at a time. Use a fresh task for each independent check.

| ID | Practice sequence | Independent checkpoint |
| --- | --- | --- |
| M0 | [Save and retrieve a note](M0-01.md), then HTTP, latency, memory, durable storage and resumable uploads | Draw a request and response, locate stored data and predict what survives a restart. |
| M1 | Photo library → shared lists → link shortener | Clarify scope, sketch APIs and SQL tables with keys and indexes. Trace a read and write, validate ownership and estimate traffic and storage with units. |
| M2 | Library checkout → parking allocation → reservation holds | Model objects, interfaces and state transitions. Write pseudocode and tests covering invalid transitions and two simultaneous requests. |
| M3 | Image hosting → search suggestions → high-traffic feed | Use load estimates to locate a bottleneck. Compare caching, indexing, replication and partitioning. Explain freshness, hot keys and cost. |
| M4 | Background jobs → notification delivery → real-time chat | Explain queues, backpressure, ordering and duplicate handling. Trace a crash and recovery without losing acknowledged work under stated assumptions. |
| M5 | Seat booking → payments → multi-region inventory | Define correctness rules, reason about transactions, consistency and network partitions. Handle retries, reconciliation and recovery. Explain what users see. |
| M6 | File sync → live collaboration → event analytics | Lead unfamiliar high-level and low-level designs. Adapt to a changed constraint. Defend security, privacy, abuse controls, cost, monitoring and rollout choices where relevant. |
| M7 | Fresh interview simulations | Pass two distinct architecture rounds and one detailed design round independently. Retest recurring gaps on new prompts. |
| M8 | Staff extension | Lead a multi-team migration with compatibility, staged rollout, rollback, competing priorities and success measures. |

## Problem sequence and evidence

Use numbered lessons within milestones and stable problem IDs. [Problem library and publication checklist](problems/README.md) · [Cloud cost sequence](costs.md)

For each problem, ask which requirement breaks first and how the learner would know. Record the predicted limit, test outcome, revision and retest. Score cost reasoning under trade-offs and stress evidence under correctness. In early lessons, ask for counts and failure predictions before introducing rates or load tests.

## Run a session

- Lesson, 45 minutes. Spend 5 on recall, 10 on explanation, 15 on a guided problem, 10 on an independent variation and 5 on feedback. Start with a prediction when there is nothing to recall.
- Mock, 45 minutes. Allow the full round for interviewing. Ask neutral questions, share requirements on request and record hints. Use the following 45-minute session for 10 minutes of reflection, 15 of feedback, 15 of targeted practice and 5 of planning.
- Stop at 45 minutes. Save unfinished work for the next session. Record actual elapsed time only when measured. No overall deadline.
- Introduce communication from the first lesson. Ask the learner to draw and narrate each flow. Accept different designs that satisfy the constraints.
- For a gap, isolate the missing concept, teach a smaller example and retry with a changed scenario. After success, revisit it in a later problem. Increase difficulty after independent evidence.

## Scoring

Record each relevant dimension as unobserved, gap, guided or independent, with one example from the learner. A neutral probe is allowed. A hint that supplies a design choice makes that part guided.

| Dimension | Architecture round | Detailed design round |
| --- | --- | --- |
| Scope | Prioritized use cases and measurable goals | Explicit behaviors and invariants |
| Constraints | Estimates change a choice | Workload or complexity informs structures |
| Design | APIs, data model and complete flows | Interfaces, state ownership and working pseudocode |
| Trade-offs | Compares alternatives against goals | Explains extensibility versus simplicity |
| Correctness | Failure recovery, access control and monitoring | Edge cases, concurrency and tests |
| Communication | Leads, adapts and summarizes on time | Walks through examples and explains changes on time |

For M0–M6 and M8 assess the row's checkpoint. For M7 require all six dimensions independently in each round. This is a proposed practice standard. Adapt mock formats to an actual interview brief when available.

## Reuse and maintenance

Copy [blank learner record](learner-template.md) outside the shared curriculum for each learner. Keep prompts and coach notes separate during delivery. Record prior exposure so a published example never counts as a fresh mock. Share only the trainer directory.

For each new lesson add a stable ID, prerequisites, objective, timed learner prompts, coach explanation, worked example, hints, common mistakes, independent variant, pass criteria and remediation. Link it above. Test it by starting with a blank learner record and no access to previous chats.

## API contracts in expected answers

Starting at M0-01 Exercise 4, show every endpoint used in the scenario in the debrief. Teach method, path, inputs, account context, sample response, success status and relevant errors. Include state annotations at failure boundaries. Introduce retries, pagination and versioning when they arise. For non-HTTP designs document the equivalent methods or messages. Teach each concept before grading it independently.
