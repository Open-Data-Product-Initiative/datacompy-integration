---
name: odp-datacompy-reconcile
description: Compare a dispatched CSV and a delivered CSV by unique record key to find missing rows, extra rows
  and changed values.
license: Apache-2.0
metadata:
  version: 0.2.0
  odps-display-name: Reconcile a delivered CSV
  odps-status: experimental
  odps-kind: skill
  odps-scope: sdk
  odps-source-type: external
  odps-release-history: RELEASE-HISTORY.md
  odps-domains: '[]'
  odps-license: '"Apache-2.0"'
  odps-owner: '"Open Data Product Initiative"'
  odps-creators: '[]'
  odps-maintainers: '[]'
  odps-sdk: '{"package":"open-data-products","version_scheme":"pep440","constraint":">=1.0.0.dev1","evidence":null}'
  odps-plugins: '[{"id":"odp-datacompy","store_plugin_id":"datacompy","required":true,"license_class":"open","installation_url":"https://github.com/Open-Data-Product-Initiative/datacompy-integration","details_url":"https://plugins.maysano.com/plugins/datacompy/"}]'
  odps-dependencies: '[]'
  odps-environments: '{"claude-code":{"evidence":null,"status":"untested","tested_versions":null},"codex":{"evidence":null,"status":"untested","tested_versions":null}}'
  odps-effects: '["read"]'
  odps-execution-paths: '["cli"]'
  odps-workflow-paths: '[]'
  odps-resources: '["assets/delivery.csv","assets/source.csv"]'
  odps-catalog-url: https://raw.githubusercontent.com/Maysano/Professional-skills-and-workflows/main/catalog/index.json
---

# Reconcile a delivered CSV

Both example files have three orders. The delivery is missing `003`, contains an unexpected `004`, and changes one shared order’s amount.

The [Open Data Product Initiative](https://github.com/Open-Data-Product-Initiative/datacompy-integration) maintains the SDK integration for [Capital One’s DataComPy library](https://github.com/capitalone/datacompy).

Explore more data product plugins in the [Maysano Shop](https://maysano.com/sdk-plugins/shop/).

Try the bundled example from this skill’s folder after setup:

```sh
open-data-products datacompy reconcile assets/source.csv assets/delivery.csv --key order_id --numeric-column amount --abs-tol 0.01 --key-limit 1 --json
```

## Goal

Find missing and extra records, changed values and schema differences in a delivery.

## Inputs

Two local UTF-8 CSVs that fit in memory, plus a unique, nonblank key in each. Use source first and delivery second.

## Checks for Claude and Codex

Use a Python 3.12 project environment. Check that `open-data-products datacompy setup --json` reports `ok: true` and lists `odp-datacompy.reconcile`. If either the SDK or integration is missing, ask before installing the tested pair in that environment:

```sh
python -m pip install "open-data-products @ git+https://github.com/Open-Data-Product-Initiative/odp-agent-sdk.git@ad07ef51cc6985e9c09bcee70838ccb333ecef8d" "odp-datacompy @ git+https://github.com/Open-Data-Product-Initiative/datacompy-integration.git@c295ef51b7216019da14f8fe30100ceda3cc382f"
```

Repeat the setup check before comparing files. If discovery fails, follow [environment troubleshooting](https://github.com/Open-Data-Product-Initiative/datacompy-integration#troubleshoot-sdk-discovery).

## Steps

Compare the files using the agreed key and rules. Report the missing and extra counts separately. For shared keys, report mismatches by column. List columns found on only one side.

## Decisions and review

Keep identifiers as text to preserve leading zeros. For an investigation, ask how many key examples to show and pass that bound with `--key-limit`. Omit it for counts only. If keys are blank or duplicated, report the error and confirm the intended record grain.

## Output

Return the comparison rules, counts and affected columns. Label any requested key samples as missing from delivery or extra in delivery.

## Example

> Compare the bundled order extracts by order_id. Show one missing and one unexpected key, and summarize any amount changes.
