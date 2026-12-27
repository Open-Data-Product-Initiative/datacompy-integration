# Can finance use yesterday’s order delivery?

A wholesale marketplace delivers a **daily settled-orders data product** to a retailer. The retailer’s finance team uses it to allocate settlement amounts to orders. In this worked example, both sides count three orders and total €254.50. Finance still needs to know whether the money was assigned to the right orders.

The product description tells the retailer what the feed is for and whom to contact. Its data contract records the shared field definitions and row grain. The dispatch notice identifies the particular batch to compare. Reconciliation supplies the evidence for the customer’s acceptance decision on that batch.

## The handoff

The parties agree that batch `retailer-A/2025-02-10/v1` covers this retailer’s orders settled on February 10 UTC. There is one row per order. The three agreed fields are `order_id`, `net_amount_minor` (canonical integer euro cents) and `currency`. Acceptance requires the same columns, order IDs, amounts and currencies. Row order can change.

| Who | What they supply |
| --- | --- |
| Provider delivery team | A read-only reference extract from the frozen outbound batch, scoped to this retailer. The dispatch notice identifies the batch, revision and reference location. In the example this is [provider/dispatched.csv](provider/dispatched.csv). |
| Customer data team | A separate export of the rows actually present in the customer’s staging table immediately after ingestion, filtered to that batch and projected to the three agreed fields. In the example this is [customer/first-load.csv](customer/first-load.csv). |
| Customer finance owner | Decides whether to release the staged batch to the settlement workflow, using the comparison as delivery evidence. |

For a receipt-only check, the customer can compare the downloaded file directly with the provider’s reference. Comparing the staging export also covers what the ingestion step loaded. If the provider supplies only a row count and total, request a record-level reference for the same batch before running this check.

## Run it as the customer

Use the [plugin installation instructions](../../README.md#install-and-verify). With the Python environment active, copy the installed skill into the project from the repository root. For Claude Code use `.claude/skills` in both commands.

```sh
mkdir -p .agents/skills
cp -R "$VIRTUAL_ENV/share/open-data-products/odp-datacompy/skills/odp-datacompy-reconcile" .agents/skills/
```

Open the repository in your agent from that environment and ask:

> Use $odp-datacompy-reconcile for batch retailer-A/2025-02-10/v1. In examples/customer-delivery, compare provider/dispatched.csv with customer/first-load.csv. Join on order_id and compare the agreed fields exactly. Show up to five missing or unexpected order IDs. Save the JSON report as first-reconciliation.json in that example directory. Explain whether the delivery meets our acceptance rule.

The skill uses the free SDK plugin. To reproduce its comparison from the repository root:

```sh
cd examples/customer-delivery
open-data-products datacompy reconcile provider/dispatched.csv customer/first-load.csv --key order_id --key-limit 5 --json > first-reconciliation.json
```

**First load — hold the batch.** The report has `source_rows: 3`, `delivered_rows: 3`, and `shared_keys: 2`. It identifies missing order `SO-1043`, unexpected order `SO-1044`, and one difference in `net_amount_minor` among the shared orders. The CLI reports how many shared values differ in each column. Inspecting the affected files separately shows that order `SO-1042` went from €47.50 to €46.50. The unexpected order offsets that €1 difference in the batch total.

## Resolve and accept

The customer keeps the staged batch out of settlement and attaches the first report and batch ID to the delivery issue. To locate the fault, compare the provider reference with the raw file the customer received. If that comparison passes, investigate the customer’s load. If it differs, resolve the discrepancy with the provider before reloading. If the provider changes the intended contents, obtain a new batch revision and reference.

In this scenario the customer corrects the load, replays it and independently exports [customer/replayed-load.csv](customer/replayed-load.csv). Keep the original reference and first report. Ask the skill:

> Use $odp-datacompy-reconcile again for the same batch. Compare examples/customer-delivery/provider/dispatched.csv with examples/customer-delivery/customer/replayed-load.csv using the same key and rules. Save replay-reconciliation.json alongside the first report. Can finance release this batch under our delivery rule?

From the same example directory, the second comparison is:

```sh
open-data-products datacompy reconcile provider/dispatched.csv customer/replayed-load.csv --key order_id --key-limit 5 --json > replay-reconciliation.json
```

**Replay — eligible for acceptance.** All three order IDs match, and there are zero missing records, extra records or differing values. The changed row order is fine. The finance owner can release this revision and retain both reports with the dispatch notice and the acceptance decision.

For recurring deliveries, run this check after each batch lands in staging and before downstream posting. Exit `0` means the extracts match under the chosen rules. Exit `1` means a completed comparison found differences. Exit `2` means the check could not complete, for example because the customer export contains duplicate order IDs. Hold the batch in the latter two cases. A matching delivery establishes agreement with the provider’s dispatched content. Business checks such as whether an order was eligible for settlement remain separate.
