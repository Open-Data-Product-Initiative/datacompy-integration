---
name: odp-datacompy-reconcile
description: Compare a dispatched CSV and a delivered CSV by unique record key to find missing rows, extra rows
  and changed values.
license: Apache-2.0
metadata:
  version: 0.1.0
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

The [Open Data Product Initiative](https://github.com/Open-Data-Product-Initiative/datacompy-integration) maintains this SDK integration for [Capital One’s DataComPy library](https://github.com/capitalone/datacompy). Its catalog ID in [Maysano SDK Plugins](https://maysano.com/sdk-plugins/) is `datacompy`.

## Goal

Compare a dispatched CSV and a delivered CSV by unique record key to find missing rows, extra rows and changed values.

## Inputs

Two local UTF-8 CSVs, source first, and a unique nonblank key. Use paths relative to this skill for its bundled example.

## Checks for Claude and Codex

**NOTE — Required: keep this section and mandatory Claude and Codex guidance:** Keep this shared guidance unchanged in every skill and workflow. Add task-specific checks after this block.

Before starting, use your normal shell to check task inputs, the output location, and required SDK and plugins. If a required SDK or plugin is missing, explain its purpose and use the verified installation instructions in this skill with the user's authorization, then recheck it and resume the original task. If installation or compatibility is unknown, stop only the affected steps and report the blocker. Do not ask for or expose credentials.

For each required commercial plugin, check whether the user already has a valid license through the documented local check or existing account. If access is missing, explain which capability requires it and suggest checking with their organization’s license administrator. Never request license secrets. Optional plugins do not block unrelated tasks. For a declared Maysano plugin, match its `store_plugin_id` exactly in https://plugins.maysano.com/api/plugin-index. For setup or access information, use only the matching `codex_info_url` from the index. If the index, ID or information URL is unavailable, report that the information link is unavailable and continue any supported local work. Do not guess a link. A listing does not establish compatibility or entitlement.

If the user wants to buy a required commercial license, show the verified `details_url` for that exact plugin in the Maysano store. Let the user complete the purchase there. Never submit an order or request payment details.

### Task-specific checks

Use Python 3.12. Verify `open-data-products datacompy setup --json` returns `ok: true`. If the SDK or odp-datacompy is missing, install the tested pair into the project environment, then repeat setup.

```sh
python -m pip install "open-data-products @ git+https://github.com/Open-Data-Product-Initiative/odp-agent-sdk.git@ad07ef51cc6985e9c09bcee70838ccb333ecef8d" "odp-datacompy @ git+https://github.com/Open-Data-Product-Initiative/datacompy-integration.git@c295ef51b7216019da14f8fe30100ceda3cc382f"
```

For setup diagnostics see [odp-datacompy-setup](https://github.com/Open-Data-Product-Initiative/datacompy-integration/tree/main/skills/odp-datacompy-setup).

## Steps

Run reconcile. Inspect missing_records, extra_records and mismatches_by_column. Include source_only_columns and delivery_only_columns. Keep identifiers as text to preserve leading zeroes. Request a bounded --key-limit only when examples are useful.

## Decisions and review

Exit 0 means match, 1 means completed with differences, and 2 means invalid input. A per-column mismatch count covers shared keys only.

## Output

Return counts, schema differences, affected columns and the comparison rules.

## Example

```sh
open-data-products datacompy reconcile assets/source.csv assets/delivery.csv --key order_id --numeric-column amount --abs-tol 0.01 --key-limit 1
```

The bundled CSVs yield one missing order, one extra order and one differing amount.
