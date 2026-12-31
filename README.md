# DataComPy integration for the Open Data Products SDK

This free SDK extension reconciles a source CSV and a delivered CSV by unique record key. The reconciliation command and Python API operate on local UTF-8 CSV extracts.

The [Open Data Product Initiative](https://github.com/Open-Data-Product-Initiative/datacompy-integration) maintains this SDK integration for [Capital One’s DataComPy library](https://github.com/capitalone/datacompy). Its catalog ID in [Maysano SDK Plugins](https://maysano.com/sdk-plugins/) is `datacompy`.

## Install the skills from skills.sh

Install all five DataComPy skills in the current project for Codex:

```sh
npx skills add Open-Data-Product-Initiative/datacompy-integration --skill '*' --agent codex -y
```

For Claude Code, use `--agent claude-code`. Each installed skill includes its source attribution and the commands to install and verify the Python SDK and plugin. [Browse the DataComPy skills on skills.sh](https://skills.sh/open-data-product-initiative/datacompy-integration).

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

## Assistant skills

Choose a skill for the job. Each folder includes instructions for Codex and Claude Code.

- [Check the effect of numeric tolerance](skills/odp-datacompy-check-tolerance/SKILL.md) — Measure which CSV column differences remain when the agreed absolute numeric tolerance is applied.
- [Reconcile a delivered CSV](skills/odp-datacompy-reconcile/SKILL.md) — Compare a dispatched CSV and a delivered CSV by unique record key to find missing rows, extra rows and changed values.
- [Set up DataComPy](skills/odp-datacompy-setup/SKILL.md) — Verify that the selected SDK environment discovers the DataComPy integration before running its workflows.
- [Trace missing delivery records](skills/odp-datacompy-trace-missing-keys/SKILL.md) — Identify records present on only one side of a CSV delivery and provide bounded examples for investigation.
- [Verify a replayed CSV delivery](skills/odp-datacompy-verify-replay/SKILL.md) — Determine whether a corrected customer load resolves discrepancies against the same frozen dispatch.

From an installation built from this revision, copy the chosen folder from `$VIRTUAL_ENV/share/open-data-products/odp-datacompy/skills/` into the project’s `.agents/skills/` for Codex or `.claude/skills/` for Claude Code. Copy the whole folder so the examples and release history travel with it.

## Build the Codex plugin ZIP

The OpenAI directory edition bundles the five skills with their fixtures and
informational setup links. To build it from a committed plugin revision, use
the Maysano catalog exporter in a Python environment with `packaging` installed.

```sh
git clone https://github.com/Maysano/Professional-skills-and-workflows.git ../maysano-skill-catalog
git -C ../maysano-skill-catalog fetch origin 34dff34c4a044e4be46b1bb6d1ea99cb1913b291
git -C ../maysano-skill-catalog checkout --detach 34dff34c4a044e4be46b1bb6d1ea99cb1913b291
python ../maysano-skill-catalog/scripts/build_codex_plugin.py . odp-datacompy-codex.zip
```

Installing this package makes the skills available in Codex. Each skill includes
the local Python runtime installation and verification commands.
