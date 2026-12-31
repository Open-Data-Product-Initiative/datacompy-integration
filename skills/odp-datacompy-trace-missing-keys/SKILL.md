---
name: odp-datacompy-trace-missing-keys
description: Identify records present on only one side of a CSV delivery and provide bounded examples for investigation.
license: Apache-2.0
metadata:
  version: 0.1.0
  odps-display-name: Trace missing delivery records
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

# Trace missing delivery records

The [Open Data Product Initiative](https://github.com/Open-Data-Product-Initiative/datacompy-integration) maintains this SDK integration for [Capital One’s DataComPy library](https://github.com/capitalone/datacompy). Its catalog ID in [Maysano SDK Plugins](https://maysano.com/sdk-plugins/) is `datacompy`.

## Goal

Identify records present on only one side of a CSV delivery and provide bounded examples for investigation.

## Inputs

Dispatch CSV, staged CSV, unique key and requested maximum example count.

## Checks for Claude and Codex

**NOTE — Required: keep this section and mandatory Claude and Codex guidance:** Keep this shared guidance unchanged in every skill and workflow. Add task-specific checks after this block.

Before starting, use your normal shell to check task inputs, the output location, and required SDK and plugins. If a required SDK or plugin is missing, explain its purpose and use the verified installation instructions in this skill with the user's authorization, then recheck it and resume the original task. If installation or compatibility is unknown, stop only the affected steps and report the blocker. Do not ask for or expose credentials.

For each required commercial plugin, check whether the user already has a valid license. If not, guide them to purchase or obtain access through the verified product page. Do not purchase automatically or ask for license secrets. Optional plugins do not block unrelated tasks. For a declared Maysano store plugin, read https://plugins.maysano.com/api/plugin-index, match its `store_plugin_id` exactly, and show its `details_url`. If the index, ID or URL is unavailable, report the blocker; do not guess a link. A store listing does not establish installation compatibility or entitlement.

### Task-specific checks

Use Python 3.12. Verify `open-data-products datacompy setup --json` returns `ok: true`. If the SDK or odp-datacompy is missing, install the tested pair into the project environment, then repeat setup.

```sh
python -m pip install "open-data-products @ git+https://github.com/Open-Data-Product-Initiative/odp-agent-sdk.git@ad07ef51cc6985e9c09bcee70838ccb333ecef8d" "odp-datacompy @ git+https://github.com/Open-Data-Product-Initiative/datacompy-integration.git@c295ef51b7216019da14f8fe30100ceda3cc382f"
```

For setup diagnostics see [odp-datacompy-setup](https://github.com/Open-Data-Product-Initiative/datacompy-integration/tree/main/skills/odp-datacompy-setup).

## Steps

Use the dispatch first. Pass --key-limit for bounded examples. Pair missing_records with missing_key_examples and extra_records with extra_key_examples. For invalid keys report the error and request comparable extracts at the agreed grain.

## Decisions and review

Keep leading zeros. Example keys may be sensitive. Return only the requested sample size. A missing example list with a limit of zero supplies no identities.

## Output

Return directional counts, bounded key examples and the affected batch identifiers supplied by the user.

## Example

```sh
open-data-products datacompy reconcile dispatch.csv staged.csv --key order_id --key-limit 3 --json
```

If dispatch has 003 where staging has 004, report 003 missing and 004 extra.
