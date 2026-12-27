# P014 · Group chat review

[Requirements](README.md) · [Cost worksheet](../../costs.md)

## R1 · One possible design

Assign increasing room sequence numbers on durable append. Resume after the last contiguous acknowledgment. Buffer later messages until gaps fill.

```mermaid
flowchart LR
    A["Sender"] --> B["Room sequencer"]
    B --> C["Message log"]
    C --> D["Connected clients"]
```

The diagram follows the main flow from sender through room sequencer and message log to connected clients. Arrows show logical dependencies or information flow.

## R2 · Stress case and retest

Reconnect after message 50. Replay 51 through 250 while 251 arrives early. Inject a duplicate 100. Require the displayed range 51 through 251 exactly once in order.

These are design predictions. Record actual observations separately. Recheck R1 after the change and explain any unmet target.

## Cost decision

Compare rereading all room history with fetching 200 missed messages. Include connection hours, storage and fan-out traffic. Apply the linked worksheet to both providers for identical demand. State any missing inputs before quoting a total.
