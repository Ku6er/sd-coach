# How design choices affect cloud bills

Start with usage. A busy hour determines how much capacity you need. Usage over the billing period determines how many metered units you buy. Two systems with the same monthly traffic can need very different peak capacity.

## Learning sequence

| Stage | Practice |
| --- | --- |
| M0 | Count how many reads and writes one action causes. |
| M1–M2 | Convert users and activity into requests, bytes and retained data. Find extra calls caused by an interface choice. |
| M3 | Compare always-on compute with scaling and calculate when caching pays for itself. |
| M4–M5 | Price retries, message deliveries, replicas, backups and traffic between locations. |
| M6–M8 | Defend a monthly budget, cost per successful operation and growth forecast while preserving reliability. |

## Reusable worksheet

Use the same workload, time interval, currency and reliability goals for both providers. Record region, date, tier, redundancy, billing units, included allowances, commitment terms and exclusions. Verify current rates with [AWS Pricing Calculator](https://calculator.aws/) and [Azure Pricing Calculator](https://azure.microsoft.com/en-us/pricing/calculator/). Keep a dated copy of the inputs and totals alongside the design.

| Meter | Quantity to estimate | AWS example | Azure example |
| --- | --- | --- | --- |
| Compute | Sum of instance counts × hours at each size | EC2 | Virtual Machines |
| Storage | Time-weighted average GB held for the month | [S3](https://aws.amazon.com/s3/pricing/) | [Blob Storage](https://azure.microsoft.com/en-us/pricing/details/storage/blobs/) |
| Operations | Reads and writes divided by their respective pricing units | S3 GET and PUT | Blob read and write operations |
| Network | GB by source, destination and direction | Data transfer | Bandwidth |
| Operations support | Log ingestion, retention, metrics and backups | CloudWatch | Azure Monitor |

For each meter, apply included usage, minimums and rounding rules, then multiply each usage tier by its rate. Sum the charges and fixed fees. Divide by successful user operations for unit cost. Include the costs of failed requests and retries in the numerator.

Compare the baseline with a changed design at both normal and peak traffic. For a cache, subtract the avoided database and transfer charges from the added cache, invalidation and network costs. A negative difference means savings. Reject the change if it breaks a freshness requirement. [Worked example](problems/P001/design.md)
