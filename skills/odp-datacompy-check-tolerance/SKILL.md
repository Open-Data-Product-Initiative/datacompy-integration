---
name: odp-datacompy-check-tolerance
description: Measure which CSV column differences remain when the agreed absolute numeric tolerance is applied.
license: Apache-2.0
metadata:
  version: 0.2.0
  odps-display-name: Check the effect of numeric tolerance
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

# Check the effect of numeric tolerance

Two example amounts differ. A tolerance of `0.01` accepts the difference between `12.000` and `12.005`. The difference between `20.000` and `20.040` remains.

The [Open Data Product Initiative](https://github.com/Open-Data-Product-Initiative/datacompy-integration) maintains the SDK integration for [Capital One’s DataComPy library](https://github.com/capitalone/datacompy).

Explore more data product plugins in the [Maysano Shop](https://maysano.com/sdk-plugins/shop/).

Try the bundled example from this skill’s folder after setup:

```sh
open-data-products datacompy reconcile assets/source.csv assets/delivery.csv --key order_id --numeric-column amount --abs-tol 0 --json
open-data-products datacompy reconcile assets/source.csv assets/delivery.csv --key order_id --numeric-column amount --abs-tol 0.01 --json
```

## Goal

Show how many numeric mismatches an agreed absolute tolerance explains.

## Inputs

Two local UTF-8 CSVs, a unique key, numeric columns and an agreed tolerance in the same units as the values.

## Checks for Claude and Codex

Use a Python 3.12 project environment. Check that `open-data-products datacompy setup --json` reports `ok: true` and lists `odp-datacompy.reconcile`. If either the SDK or integration is missing, ask before installing the tested pair in that environment:

```sh
python -m pip install "open-data-products @ git+https://github.com/Open-Data-Product-Initiative/odp-agent-sdk.git@ad07ef51cc6985e9c09bcee70838ccb333ecef8d" "odp-datacompy @ git+https://github.com/Open-Data-Product-Initiative/datacompy-integration.git@c295ef51b7216019da14f8fe30100ceda3cc382f"
```

Repeat the setup check before comparing files. If discovery fails, follow [environment troubleshooting](https://github.com/Open-Data-Product-Initiative/datacompy-integration#troubleshoot-sdk-discovery).

## Steps

Run an exact numeric comparison with `--abs-tol 0`. Repeat it with the agreed tolerance, keeping the files, key and selected columns identical. Compare `mismatches_by_column` in the two reports.

## Decisions and review

One tolerance applies to every selected numeric column. Run separate comparisons for columns with different units or thresholds. Numeric comparisons use float64. Keep identifiers and precision-sensitive minor-unit amounts as exact text when required.

## Output

Give the threshold and units, before-and-after mismatch counts and any remaining key or schema differences.

## Example

> Compare the bundled amounts exactly, then with a tolerance of 0.01. How many mismatches remain?
