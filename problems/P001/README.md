# P001 · Cross-device notes

An authenticated user saves “milk” on a laptop and opens the note on a phone. Both devices are online. A single user edits at a time. Offline editing and simultaneous updates are out of scope.

| ID | Requirement | Acceptance check |
| --- | --- | --- |
| R1 | Durable saves | Every confirmed edit survives an app restart. Never confirm a rejected write. |
| R2 | Private notes | A different account cannot read or change the note even with its ID. |
| R3 | Fresh reads | After a confirmed edit, the next successful read returns the latest text. |
| R4 | Burst capacity | Handle 120 requests per second for 60 seconds with zero queued requests at the end of each second in the simplified model. |

Draw the components and messages. Where does the note live? What happens if saving fails? Later, compare one and two servers, then estimate the effect of reading less often.

M0-01 focuses on R1 and R3. In M0-02, trace an HTTP read after restart and test R2 with another account. Revisit R4 and cost during M3.

[Reference design and test results](design.md)
