# P011 · Follower feed review

[Requirements](README.md) · [Cost worksheet](../../costs.md)

## R1 · One possible design

Materialize ordinary author posts into inboxes. Merge popular authors at read time using a stable timestamp and ID ordering.

```mermaid
flowchart LR
    A["Reader"] --> B["Feed merger"]
    B --> C["Inbox and author streams"]
    C --> D["Post store"]
```

The diagram follows the main flow from reader through feed merger and inbox and author streams to post store. Arrows show logical dependencies or information flow.

## R2 · Stress case and retest

Copying takes at least 100 seconds. Publish one popular post and check a fresh reader sees it within 10 seconds via the author stream. Deduplicate by post ID.

These are design predictions. Record actual observations separately. Recheck R1 after the change and explain any unmet target.

## Cost decision

Compare five million inbox writes per post with extra reads for active followers. Count only readers who open the feed. Apply the linked worksheet to both providers for identical demand. State any missing inputs before quoting a total.
