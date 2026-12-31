---
name: odp-datacompy-verify-replay
description: Determine whether a corrected customer load resolves discrepancies against the same frozen dispatch.
license: Apache-2.0
metadata:
  version: 0.2.0
  odps-display-name: Verify a corrected CSV delivery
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
  odps-resources: '["assets/dispatched.csv","assets/first-load.csv","assets/replayed-load.csv"]'
  odps-catalog-url: https://raw.githubusercontent.com/Maysano/Professional-skills-and-workflows/main/catalog/index.json
---

# Verify a corrected CSV delivery

The first delivery is missing `SO-1043`, adds `SO-1044`, and changes one amount. The corrected delivery matches all three dispatched orders even though their row order changed.

The [Open Data Product Initiative](https://github.com/Open-Data-Product-Initiative/datacompy-integration) maintains the SDK integration for [Capital One’s DataComPy library](https://github.com/capitalone/datacompy).

Explore more data product plugins in the [Maysano Shop](https://maysano.com/sdk-plugins/shop/).

Try the bundled example from this skill’s folder after setup:

```sh
open-data-products datacompy reconcile assets/dispatched.csv assets/first-load.csv --key order_id --key-limit 1 --json
open-data-products datacompy reconcile assets/dispatched.csv assets/replayed-load.csv --key order_id --key-limit 1 --json
```

## Goal

Check whether a corrected delivery resolves the original discrepancies.

## Inputs

One frozen source CSV, the first delivery, the corrected delivery, and the agreed key and comparison rules.

## Checks for Claude and Codex

Use a Python 3.12 project environment. Check that `open-data-products datacompy setup --json` reports `ok: true` and lists `odp-datacompy.reconcile`. If either the SDK or integration is missing, ask before installing the tested pair in that environment:

```sh
python -m pip install "open-data-products @ git+https://github.com/Open-Data-Product-Initiative/odp-agent-sdk.git@ad07ef51cc6985e9c09bcee70838ccb333ecef8d" "odp-datacompy @ git+https://github.com/Open-Data-Product-Initiative/datacompy-integration.git@c295ef51b7216019da14f8fe30100ceda3cc382f"
```

Repeat the setup check before comparing files. If discovery fails, follow [environment troubleshooting](https://github.com/Open-Data-Product-Initiative/datacompy-integration#troubleshoot-sdk-discovery).

## Steps

Compare each delivery independently with the frozen source using identical options. Save the first report even when it finds differences, then check the corrected delivery. Compare missing and extra keys, changed values and schema differences.

## Decisions and review

Exit 1 on the first run is an expected comparison result. Exit 2 means the comparison failed. A corrected delivery must pass its own check. The user owns the release decision.

## Output

Identify both deliveries and the source revision. Report discrepancies before and after correction and state whether the corrected delivery matches.

## Example

> Compare both bundled deliveries against the original dispatch. Did the corrected delivery fix every discrepancy?
