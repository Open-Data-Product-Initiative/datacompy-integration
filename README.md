# DataComPy integration for the Open Data Products SDK

This free SDK extension reconciles a source CSV and a delivered CSV by unique record key. The reconciliation command and Python API operate on local UTF-8 CSV extracts.

## Use the skill

Enable [`odp-datacompy-reconcile`](skills/odp-datacompy-reconcile/SKILL.md) in your agent host and ask:

> Use $odp-datacompy-reconcile to compare source.csv with delivery.csv. Join on order_id and compare amount with an absolute tolerance of 0.01.

The skill calls `open-data-products datacompy reconcile` with your files and explains
the plugin's result. To try the bundled data, ask the skill to run its example.

Try the [customer delivery acceptance case](examples/customer-delivery/README.md). A retailer reconciles its staged orders against the provider’s dispatch before releasing a settlement batch. Both sides report the same row count and total. The skill finds which records differ, then checks the corrected load.

## Install and verify

From a checkout of this repository in a Python 3.12 environment, install the SDK
revision with plugin discovery and the integration together.

```sh
python -m pip install "git+https://github.com/Open-Data-Product-Initiative/odp-agent-sdk.git@ad07ef51cc6985e9c09bcee70838ccb333ecef8d" .
open-data-products datacompy setup --json
```

Skills are installed under `share/open-data-products/odp-datacompy/skills/` in the
Python environment. Select the skill directory in your agent host.

## Development

Install `pytest` and run `python -m pytest -q` after installing the package.
This repository follows the Maysano reference plugin descriptor, command and
skill packaging conventions. To check a standard installed wheel with the
reference tooling, run `reference-plugin conformance --distribution odp-datacompy --json`.
For the optional native build, run the reference checkout's
`tools/build_plugins.py` with this repository as a source argument and
`ODPI_REFERENCE_BUILD=1`. Standard source and wheel installs use public build tooling.

License: Apache-2.0.

## Comparison details

Both example files contain three records. The report identifies missing order
`003`, unexpected order `004`, and one changed amount among the shared keys.
Exit codes are 0 for a match, 1 for completed comparisons with differences,
and 2 for invalid input. The default report contains counts and column names.
Request key examples explicitly with `--key-limit`.

Files must fit in memory. Headers are case-sensitive. Rows are joined by one
unique, non-blank key preserved as text. All fields use exact text comparison
unless selected with `--numeric-column`. Selected columns use floating-point
comparison, with empty cells treated as missing and absolute tolerance defaulting
to zero. Keep identifiers and precision-sensitive decimal values as text when
exact representation matters. Extra or missing columns count as differences.

Python callers can use the same operation:

```python
from odp_datacompy.reconcile import reconcile

report = reconcile("source.csv", "delivery.csv", key="order_id",
                   numeric_columns=["amount"], abs_tol=0.01)
```
