# Validation rules

Validation runs in two phases: **schema errors** (blocking) and **warnings**
(informational unless `--fail-on-warnings` is used).

## Blocking rules

1. **JSON Schema** — `data.json` must satisfy `schema/data.schema.json`.
2. **Duplicate links** — Normalized repository URLs must be unique.
3. **Empty technology names** — Technology strings cannot be blank.

## Warning rules

1. **Missing labels** — Entries without `label` still render as `n/a` but are flagged.
2. **Tracking parameters** — `utm_*` and similar query strings are discouraged.
3. **GitHub URL shape** — GitHub links should be `https://github.com/owner/repo` without extra path segments.
4. **Strict labels** (optional) — `--strict-labels` warns when labels are uncommon for beginner-friendly work.

## CLI examples

```bash
# From repository root
make validate
make test
make check

# Or directly
PYTHONPATH=.github/scripts python3 .github/scripts/validate_data.py
PYTHONPATH=.github/scripts pytest .github/scripts
PYTHONPATH=.github/scripts python3 .github/scripts/afb_check.py
```
