# P001 · Reference design

[Requirements](README.md) · [Run the model](check.py)

## Components

Both devices use the same service. Each app worker checks the signed-in account. A shared durable store holds records keyed by account and note ID.

```mermaid
flowchart LR
    L[Laptop] --> A[Notes API]
    P[Phone] --> A
    A --> S[(Durable note store)]
```

## Save, then read

The service confirms a save only after storage accepts it. The phone reads through the service using the same account. Assume successful reads see the latest completed write.

```mermaid
sequenceDiagram
    participant Laptop
    participant API
    participant Store
    participant Phone
    Laptop->>API: Save note 7
    API->>Store: Write account and note 7
    alt Write committed
        Store-->>API: Durable
        API-->>Laptop: Saved
        Note over Laptop: Browser closes
        Note over Store: Note 7 remains committed
        Phone->>API: Open note 7
        API->>Store: Read account and note 7
        Store-->>API: milk
        API-->>Phone: milk
    else Write rejected
        Store-->>API: Failed
        API-->>Laptop: Save failed
    end
```

Use a server-issued note ID. For edits and reads, check ownership before touching data. A timeout after submission leaves the outcome uncertain. Read back the stored version before deciding whether to retry.

## Edit and reopen · Exercise 3

```mermaid
sequenceDiagram
    participant Phone
    participant API
    participant Store
    participant Laptop
    Phone->>API: PUT /v1/notes/7 with Buy bread
    API->>Store: Update note 7 for signed-in account
    Store-->>API: Committed
    API-->>Phone: 200 OK
    Note over Phone: App closes
    Note over Store: Note 7 still contains Buy bread
    Laptop->>API: GET /v1/notes/7
    API->>Store: Read note 7 for signed-in account
    Store-->>API: Buy bread
    API-->>Laptop: 200 OK with Buy bread
```

Both endpoints require a signed-in account. PUT replaces the editable content with JSON `{"text":"Buy bread"}`. GET has no request body. Both return 200 with `{"id":7,"text":"Buy bread"}` on success. Return 400 for missing text on PUT, 401 for no session and 404 for a missing or inaccessible note. See the [bookmark contract](../../M0-01.md) for creating and listing records.

## Requirement checks

Run `python3 check.py` in this folder. The local model exercises rules and queue arithmetic. Real authentication, persistence, network delays and throughput still require deployment tests.

| ID | Challenge | Outcome in the model | Design response |
| --- | --- | --- | --- |
| R1 | Restart worker after save, then reject an edit | Prior value remains and failed edit returns false | Keep state outside workers and wait for confirmation |
| R2 | Another account attempts a read and edit | Neither succeeds | Derive account from authenticated identity |
| R3 | Change milk to bread, then read | Returns bread | Bypass stale cached copies |
| R4 | Send 80, 100, then 120 requests/s in separate 60-second runs | One worker at assumed 100/s passes first two, accumulates 1,200 pending at 120/s | Repeat with two workers at 120/s. Zero pending if storage keeps up. |
| R4 | Limit shared storage to 90/s with two workers at 120/s | 1,800 pending after 60 seconds | Raise storage capacity to 120/s and repeat. Zero pending with no headroom. |

For a deployment, repeat each load with a mix of 80% reads and 20% writes. Observe actual queue depth, failed requests and 95th percentile latency. Reject any design that drops requests to hide a backlog. Recheck R1–R3 during load.

## Cost exercise

Assume 30 days, 1,000 active users daily, each making 10 saves and 40 reads a day. This is 300,000 writes and 1,200,000 reads per month. The burst is part of those totals. Assume one object per note, one storage operation per request and 10 GB average retained data.

| Option | AWS S3 Standard | Azure Blob Storage Hot |
| --- | --- | --- |
| Read on every open and poll | 300 PUT units and 1,200 GET units of 1,000 | 30 write units and 120 read units of 10,000 |
| Remove 20 redundant polls per user daily | 300 PUT units and 600 GET units | 30 write units and 60 read units |

Keep a fresh read on every open to preserve R3. Removing polls trades away automatic refresh on an already open screen. Multiply the avoided units by the appropriate [regional rates](../../costs.md). At an illustrative $0.50 per million reads, 600,000 avoided reads save $0.30 monthly. This example rate is fictional. A dedicated cache costing $10 monthly would lose money on read charges alone.

A second always-on worker adds 720 worker-hours per 30-day month. Compare this with scaling ahead of predictable bursts. Include startup time and repeat R4 before accepting the savings. These are partial cost comparisons. Add storage, routing, compute, transfer and monitoring to estimate the full bill.
