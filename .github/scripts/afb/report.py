from __future__ import annotations

import json
from typing import Any


def format_validation_report(errors: list[str], warnings: list[str]) -> str:
    lines = ["# Validation report", ""]
    lines.append(f"- Errors: **{len(errors)}**")
    lines.append(f"- Warnings: **{len(warnings)}**")
    lines.append("")

    if errors:
        lines.append("## Errors")
        lines.extend(f"- {message}" for message in errors)
        lines.append("")

    if warnings:
        lines.append("## Warnings")
        lines.extend(f"- {message}" for message in warnings)
        lines.append("")

    if not errors and not warnings:
        lines.append("_No issues found._")

    return "\n".join(lines)


def format_stats_markdown(stats: dict[str, Any]) -> str:
    lines = [
        "# Repository statistics",
        "",
        f"- Data version: `{stats['version']}`",
        f"- Repositories: **{stats['repository_count']}**",
        f"- Sponsors: **{stats['sponsor_count']}**",
        f"- Technology slugs: **{stats['technology_slug_count']}**",
        f"- Entries missing labels: **{stats['missing_label_count']}**",
        "",
        "## Link hosts",
    ]
    for host, count in sorted(stats["link_hosts"].items()):
        lines.append(f"- {host}: {count}")

    lines.extend(["", "## Top labels"])
    for label, count in stats["top_labels"]:
        lines.append(f"- {label}: {count}")

    lines.extend(["", "## Top technologies"])
    for technology, count in stats["top_technologies"]:
        lines.append(f"- {technology}: {count}")

    return "\n".join(lines)


def stats_as_json(stats: dict[str, Any]) -> str:
    return json.dumps(stats, indent=2, sort_keys=True)
