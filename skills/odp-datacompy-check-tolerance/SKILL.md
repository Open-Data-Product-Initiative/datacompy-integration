---
name: odp-datacompy-check-tolerance
description: Measure which CSV column differences remain when the agreed absolute numeric tolerance is applied.
license: Apache-2.0
metadata:
  version: 0.1.0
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
  odps-resources: '[]'
  odps-catalog-url: https://raw.githubusercontent.com/Maysano/Professional-skills-and-workflows/main/catalog/index.json
---

# Check the effect of numeric tolerance

The [Open Data Product Initiative](https://github.com/Open-Data-Product-Initiative/datacompy-integration) maintains this SDK integration for [Capital One’s DataComPy library](https://github.com/capitalone/datacompy). Its catalog ID in [Maysano SDK Plugins](https://maysano.com/sdk-plugins/) is `datacompy`.

## Goal

Measure which CSV column differences remain when the agreed absolute numeric tolerance is applied.

## Inputs

Source and delivered CSV, key, numeric column names and agreed absolute tolerance.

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

Compare with the numeric columns at --abs-tol 0, then with the agreed tolerance, preserving key and inputs. Compare mismatches_by_column and counts for each run. The one tolerance applies to every selected numeric column.

## Decisions and review

Numeric comparison uses float64. Keep precision-sensitive identifiers or canonical minor-unit amounts as exact text when required. A tolerance cannot resolve missing keys.

## Output

Report both mismatch counts, tolerance and units as supplied, and remaining record or schema differences.

## Example

```sh
open-data-products datacompy reconcile a.csv b.csv --key id --numeric-column value --abs-tol 0
open-data-products datacompy reconcile a.csv b.csv --key id --numeric-column value --abs-tol 0.01
```

For 12.000 versus 12.005 the numeric mismatch disappears in the second run.
