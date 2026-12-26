---
name: odp-datacompy-reconcile
description: Reconcile a local source CSV with its delivered CSV by unique record key and explain missing records, extra records, and value differences.
---

Use the source snapshot first and the customer delivery second. Identify the
agreed unique key. Identifiers retain leading zeroes. Compare text exactly by
default. Supply numeric fields and their absolute tolerance only when the
user's comparison calls for floating-point semantics.

From the repository checkout the example is runnable:

```sh
odp-datacompy reconcile examples/source.csv examples/delivery.csv --key order_id --numeric-column amount --abs-tol 0.01
```

Expect one missing record, one extra, and one differing amount. Exit 1 is a
completed comparison with differences. Exit 2 means the comparison could not
complete. Report missing and extra counts separately from value mismatches
among shared records. Use `--key-limit N` when examples of record keys are needed.
