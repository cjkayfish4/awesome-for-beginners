# Build and validation architecture

This repository treats `data.json` as the single source of truth. Tooling under
`.github/scripts/afb/` validates, analyzes, and renders the public README.

## Pipeline overview

```mermaid
flowchart TD
    A[data.json] --> B[afb.validate]
    A --> C[afb.categories]
    B --> D{errors?}
    D -->|yes| E[fail CI / PR check]
    D -->|no| F[afb.render]
    C --> F
    G[README-template.j2] --> F
    F --> H[README.md on main only]
```

## Module responsibilities

| Module | Role |
| --- | --- |
| `afb.io` | Load `data.json` from the repository root |
| `afb.validate` | JSON Schema + duplicate link checks + warnings |
| `afb.links` | GitHub URL parsing and tracking-parameter detection |
| `afb.categories` | Group repositories for the README table of contents |
| `afb.render` | Jinja2 template rendering |
| `afb.stats` | Aggregate label/technology/host metrics |
| `afb.report` | Markdown/JSON formatting for human-readable output |
| `afb.migrations` | Version migration hooks for future schema bumps |
| `afb.cli` | Unified CLI (`validate`, `render`, `stats`, `check`) |

## CI integration

| Workflow | Trigger | Purpose |
| --- | --- | --- |
| `validate-data.yml` | Pull requests | Block invalid `data.json` before review |
| `test.yml` | Pull requests | Run pytest for the `afb` package |
| `build.yml` | Push to `main` | Validate, render, and commit README updates |
| `link-check.yml` | PR + schedule | External link integrity for `data.json` |

Pull requests should **not** commit `README.md` directly. The invalid-PR workflow
closes changes that edit the generated README without going through `data.json`.
