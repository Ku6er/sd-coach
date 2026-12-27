# Traditional system design · 50 sessions

Each row is one 45-minute session. Read the problem first. The final column describes what you should be able to demonstrate. The second session in each pair changes a constraint or exposes a failure. Revisit a gap with a fresh exercise before moving on. Session numbers describe the planned sequence, with no deadline or cap on extra practice.

[Coach guide and rubric](README.md) · [Problem library](problems/README.md) · [AWS and Azure costs](costs.md)

Use the first session to sketch, clarify and estimate. In the second, test a weakness, revise, retest and compare cost. Start with counts before introducing prices. In M7 reserve the full first session of each pair for a mock and the next for debrief. Published examples are for rehearsal. Substitute an unseen equivalent for scored runs.

## M0 · Request fundamentals

| Session | Problem | What makes it harder | What you will learn |
| --- | --- | --- | --- |
| 01 · M0-01 | [Cross-device notes](problems/P001/README.md) — Save a note on a laptop and open it on a phone. | Start with one writer and two devices. | Draw the request, durable write and reply. |
| 02 · M0-02 | [Cross-device notes](problems/P001/README.md) — The app restarts after a save. Can a stranger read the note by guessing its ID? | A restart removes memory and a second account changes who may read. | Trace HTTP requests, ownership checks and persistent state. |
| 03 · M0-03 | [Photo upload](problems/P002/README.md) — Upload a 4 MB photo over a 1 MB/s link. Can it finish in 3 seconds? | The note was tiny. Transfer time now dominates. | Separate transfer time from server latency. |
| 04 · M0-04 | [Photo upload](problems/P002/README.md) — The connection drops after 3 MB. Finish with at most 1 MB of retransmitted data. | The server must remember partial progress. | Draw a resumable transfer and distinguish temporary from published data. |

## M1 · Services and data

| Session | Problem | What makes it harder | What you will learn |
| --- | --- | --- | --- |
| 05 · M1-01 | [Personal photo library](problems/P003/README.md) — List the newest 20 of 10,000 photos owned by one account. | A completed upload must now be searchable among many records. | Define an HTTP endpoint, SQL keys and a sorting index. |
| 06 · M1-02 | [Personal photo library](problems/P003/README.md) — A new upload arrives between pages. Return the next 20 original rows without duplicates. | Positions move during pagination. | Explain stable ordering and estimate metadata storage. |
| 07 · M1-03 | [Shared shopping list](problems/P004/README.md) — Let an owner invite two editors and one viewer. Only editors and the owner may change items. | Multiple people now share the same record with different rights. | Model membership and authorize each operation. |
| 08 · M1-04 | [Shared shopping list](problems/P004/README.md) — Revoke one editor while their browser stays open. Reject every edit begun after revocation commits. | A previously valid permission expires. | Trace stale permissions and define a transaction boundary. |
| 09 · M1-05 | [Short links](problems/P005/README.md) — Issue short public links for 100,000 new destinations daily. Estimate a year of storage. | Public identifiers must be unique across all owners. | Size a key space and sketch create and redirect APIs. |
| 10 · M1-06 | [Short links](problems/P005/README.md) — Two clients request the same alias at once. Then redirects peak at 20 times average. | Concurrent claims and read load introduce two limits. | Prove uniqueness and calculate peak requests per second. |

## M2 · Object design and concurrency

| Session | Problem | What makes it harder | What you will learn |
| --- | --- | --- | --- |
| 11 · M2-01 | [Library checkout](problems/P006/README.md) — A library has three copies of a title. Design borrow and return operations for each copy. | A unique ID now moves through legal states over time. | Draw objects, methods and valid transitions. |
| 12 · M2-02 | [Library checkout](problems/P006/README.md) — Two readers claim the last copy. A return is then submitted twice. | Concurrency must preserve the lifecycle across repeated commands. | Write pseudocode and tests for one active loan per copy. |
| 13 · M2-03 | [Parking garage](problems/P007/README.md) — Allocate the smallest compatible free space for bikes, cars and vans. | Copies were interchangeable. Spaces have compatibility and priority rules. | Separate allocation policy from state changes. |
| 14 · M2-04 | [Parking garage](problems/P007/README.md) — Two entrances select the same last large space. Admit at most one van and keep small spaces usable. | A policy decision may go stale before commitment. | Implement conditional assignment and a bounded retry. |
| 15 · M2-05 | [Expiring room holds](problems/P008/README.md) — Hold a meeting room for five minutes before confirmation. | An allocation can expire without any explicit release. | Model a clock, hold identity and expiry transitions. |
| 16 · M2-06 | [Expiring room holds](problems/P008/README.md) — A delayed confirmation for an old hold arrives after reassignment. Reject it even if cleanup is late. | Time and identity must agree during a race. | Test exact time boundaries with a controllable clock. |

## M3 · Scaling reads and writes

| Session | Problem | What makes it harder | What you will learn |
| --- | --- | --- | --- |
| 17 · M3-01 | [Image delivery](problems/P009/README.md) — Serve 1 MB thumbnails at 1,000 reads per second. Origin capacity is 200 reads per second. | A correct service can still collapse under heavy reads. | Calculate the minimum cache hit rate and transfer volume. |
| 18 · M3-02 | [Image delivery](problems/P009/README.md) — A popular image changes. Serve the new version within 30 seconds without overwhelming the origin. | Freshness now competes with cache efficiency. | Trace invalidation, cold misses and request coalescing. |
| 19 · M3-03 | [Search suggestions](problems/P010/README.md) — Return five prefix matches from a million product names within 100 ms at the 95th percentile. | Lookups now match many records and require ranking. | Contrast prefix indexes with scanning and define a latency test. |
| 20 · M3-04 | [Search suggestions](problems/P010/README.md) — One prefix gets 60% of 10,000 requests per second. Update rankings within one minute. | Popularity is uneven and results keep changing. | Choose partitions, replicas and a refresh interval. |
| 21 · M3-05 | [Follower feed](problems/P011/README.md) — Show the newest 20 posts from accounts a reader follows. | Each result now depends on a different set of sources per reader. | Compare assembling on read with copying on write. |
| 22 · M3-06 | [Follower feed](problems/P011/README.md) — One author has 5 million followers. Make a post visible within 10 seconds at 50,000 inbox writes per second. | One write can trigger millions of downstream writes. | Quantify write amplification and defend a hybrid feed. |

## M4 · Asynchronous systems

| Session | Problem | What makes it harder | What you will learn |
| --- | --- | --- | --- |
| 23 · M4-01 | [Background exports](problems/P012/README.md) — Run 600 report jobs per minute. Each occupies one worker for two seconds. | Feed updates become durable jobs that must survive worker crashes. | Calculate service capacity and explain queue acknowledgments. |
| 24 · M4-02 | [Background exports](problems/P012/README.md) — A burst of 900 jobs arrives above normal traffic. Drain it in three minutes even if a worker dies. | The system needs spare capacity and safe retries. | Estimate backlog recovery and design idempotent output. |
| 25 · M4-03 | [Notification delivery](problems/P013/README.md) — Send account alerts by email and SMS with independent delivery status. | An external provider can accept work while the local worker times out. | Define per-channel state and retry limits. |
| 26 · M4-04 | [Notification delivery](problems/P013/README.md) — SMS fails for ten minutes at 50 alerts per second. Keep email flowing and clear SMS within ten more minutes. | One dependency can block healthy work and amplify costs. | Isolate queues, throttle retries and handle uncertain outcomes. |
| 27 · M4-05 | [Group chat](problems/P014/README.md) — Deliver messages in order within a room to 100 connected users. | Unlike independent alerts, recipients must agree on ordering. | Explain persistent connections, sequence numbers and history. |
| 28 · M4-06 | [Group chat](problems/P014/README.md) — A phone disconnects for 200 messages and receives duplicates on reconnect. Recover without gaps. | Live traffic overlaps historical replay. | Design a resume cursor and a gap test. |

## M5 · Distributed correctness

| Session | Problem | What makes it harder | What you will learn |
| --- | --- | --- | --- |
| 29 · M5-01 | [Concert booking](problems/P015/README.md) — Protect 100 seats during 10,000 simultaneous purchase attempts. Give each buyer a stable result. | Ordering messages is insufficient when each accepted request consumes scarce stock. | Combine admission control with atomic reservations. |
| 30 · M5-02 | [Concert booking](problems/P015/README.md) — One buyer retries after a lost reply while a hold expires. Never sell a seat twice. | A timeout makes the outcome ambiguous across services. | Trace a retry through a durable booking state machine. |
| 31 · M5-03 | [Payment reconciliation](problems/P016/README.md) — Authorize payment for a held seat and issue a ticket only after capture succeeds. | A second organization owns the money and cannot join the booking transaction. | Define authorization, capture and compensation. |
| 32 · M5-04 | [Payment reconciliation](problems/P016/README.md) — The bank captured funds but its callback is lost for an hour. Resolve each charge without a second capture. | Local state can disagree with external financial records. | Reconcile two ledgers and explain pending status. |
| 33 · M5-05 | [Regional inventory](problems/P017/README.md) — Sell 1,000 units from two regions. Continue local sales during a network outage. | There are now two active decision makers that cannot always communicate. | Explain consistency versus availability and partition stock. |
| 34 · M5-06 | [Regional inventory](problems/P017/README.md) — Region A needs 800 units but owns 600 during a partition. Prevent overselling and account for declined demand. | Spare global capacity may be unreachable. | Defend bounded local quotas and safe recovery. |

## M6 · Complex systems

| Session | Problem | What makes it harder | What you will learn |
| --- | --- | --- | --- |
| 35 · M6-01 | [Offline file sync](problems/P018/README.md) — Two laptops edit the same 100 MB file offline. Preserve both edits on reconnection. | Unlike stock quotas, arbitrary content cannot be divided in advance. | Use version history, conflict copies and chunk manifests. |
| 36 · M6-02 | [Offline file sync](problems/P018/README.md) — Each laptop changes a different 1 MB block. Resume a failed upload with at most one extra block. | Conflict handling must now be bandwidth efficient. | Explain content comparison and atomic publication. |
| 37 · M6-03 | [Collaborative editor](problems/P019/README.md) — Three authors edit the same paragraph live. All clients must converge after delivery. | Conflict copies interrupt active collaboration. Edits need a shared interpretation. | Specify insertion order and how edits are rebased. |
| 38 · M6-04 | [Collaborative editor](problems/P019/README.md) — One editor reconnects with 50 offline edits after another deleted the paragraph. | Old operations may refer to missing content. | Define conflict semantics and test replay determinism. |
| 39 · M6-05 | [Live analytics](problems/P020/README.md) — Count unique visitors per minute from 50,000 events per second across 100 tenants. | One document stream becomes many streams with independent clocks and privacy boundaries. | Partition by tenant, define event time and size state. |
| 40 · M6-06 | [Live analytics](problems/P020/README.md) — Five percent arrive up to two minutes late. Publish a provisional count in 10 seconds and a final count three minutes after window close. | Completeness competes with freshness, memory and cost. | Design corrections, retention and a tenant-safe dashboard. |

## M7 · Interview rehearsals

| Session | Problem | What makes it harder | What you will learn |
| --- | --- | --- | --- |
| 41 · M7-01 | [Detailed design rehearsal](problems/P021/README.md) — Design a parcel locker that allocates compartments and issues single-use pickup codes. | After guided systems work, independently defend precise method contracts under a 45-minute limit. | Produce class boundaries, transitions and adversarial tests. |
| 42 · M7-02 | [Detailed design rehearsal](problems/P021/README.md) — Replay two pickup requests while the door sensor is offline. Show what remains uncertain. | The debrief must explain physical side effects that software cannot roll back. | Repair a failing interleaving and test a new one. |
| 43 · M7-03 | [Architecture rehearsal](problems/P022/README.md) — Design a city bike rental service for 500 stations. Prevent two users unlocking the same bike. | A single controller becomes a distributed fleet with unreliable links. | Lead a full architecture round from requirements to operations. |
| 44 · M7-04 | [Architecture rehearsal](problems/P022/README.md) — Ten stations disconnect during rush hour. Explain safe rentals and eventual reconciliation. | The repair must balance rider convenience with exclusive ownership. | Quantify unavailable capacity and defend degraded service. |
| 45 · M7-05 | [Architecture under overload](problems/P023/README.md) — Design a regional outage alert service for 2 million subscribers. Deliver within ten minutes under normal conditions. | Fleet actions become time-critical mass delivery across independent providers. | Estimate throughput, prioritize recipients and defend failure behavior. |
| 46 · M7-06 | [Architecture under overload](problems/P023/README.md) — Lose the largest provider halfway through. Determine whether the deadline still holds. | A recovery claim now needs a numerical capacity argument. | Recompute the deadline and propose a tested fallback. |

## M8 · Staff-level migrations

| Session | Problem | What makes it harder | What you will learn |
| --- | --- | --- | --- |
| 47 · M8-01 | [Shared delivery platform](problems/P024/README.md) — Move three teams with different retry rules onto one notification platform without changing their clients. | The previous delivery design now has several owners and compatibility contracts. | Define service boundaries, adapters and team responsibilities. |
| 48 · M8-02 | [Shared delivery platform](problems/P024/README.md) — One team rolls back while the others continue. Prevent duplicate external sends. | Old and new implementations coexist during migration. | Specify per-team cutover, observability and rollback triggers. |
| 49 · M8-03 | [Regional platform migration](problems/P025/README.md) — Move the shared delivery platform and its history to two regions without losing acknowledged events. | A routing rollback must now preserve distributed state and data ownership. | Design backfill, change capture, cutover gates and ownership transfer. |
| 50 · M8-04 | [Regional platform migration](problems/P025/README.md) — A region fails mid-cutover. Restore service within 15 minutes with no acknowledged event lost and report the extra cost. | Recovery, budget and migration safety must hold simultaneously. | Defend a staged plan with measurable go or stop criteria. |
