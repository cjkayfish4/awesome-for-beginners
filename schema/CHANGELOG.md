# Data schema changelog

## Version 1 (current)

- Added required top-level `version` integer field.
- Documented `sponsors`, `technologies`, and `repositories` collections.
- Repository `label` is optional at schema level (warned by tooling).
- Repository links allow any `https://` URI to support GitLab and other hosts.

## Planned version 2 (not enabled)

- `afb.migrations.migrate_v1_to_v2` stub exists for future breaking changes.
- No data files use version 2 yet.
