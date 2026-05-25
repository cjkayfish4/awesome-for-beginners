from __future__ import annotations

import json
import sys
from pathlib import Path

import click

from afb.exceptions import ValidationFailed
from afb.io import load_data
from afb.render import render_readme
from afb.report import format_stats_markdown, format_validation_report, stats_as_json
from afb.stats import build_repository_stats
from afb.validate import ensure_valid, validate_data_detailed


@click.group()
def cli() -> None:
    """Awesome-for-beginners data tooling."""


@cli.command("validate")
@click.option("--strict-labels", is_flag=True, help="Warn on uncommon beginner labels.")
@click.option("--report", type=click.Path(path_type=Path), help="Write markdown report.")
@click.option("--fail-on-warnings", is_flag=True, help="Exit non-zero when warnings exist.")
def validate(strict_labels: bool, report: Path | None, fail_on_warnings: bool) -> None:
    """Validate data.json against schema and repository rules."""
    result = validate_data_detailed(strict_labels=strict_labels)
    if report:
        report.write_text(
            format_validation_report(result.errors, result.warnings),
            encoding="utf-8",
        )

    for warning in result.warnings:
        print(f"warning: {warning}", file=sys.stderr)

    if result.errors:
        for error in result.errors:
            print(f"error: {error}", file=sys.stderr)
        raise SystemExit(1)

    if fail_on_warnings and result.warnings:
        print("validation warnings treated as errors", file=sys.stderr)
        raise SystemExit(1)

    print("data.json is valid.")


@cli.command("render")
@click.option("--output", type=click.Path(path_type=Path), help="Optional README output path.")
def render(output: Path | None) -> None:
    """Render README.md from data.json."""
    render_readme(output_path=output)
    destination = output or "README.md"
    print(f"Wrote {destination}")


@cli.command("stats")
@click.option("--json", "as_json", is_flag=True, help="Emit JSON instead of markdown.")
@click.option("--output", type=click.Path(path_type=Path), help="Write stats to a file.")
def stats(as_json: bool, output: Path | None) -> None:
    """Summarize repository entries in data.json."""
    payload = load_data()
    summary = build_repository_stats(payload)
    content = stats_as_json(summary) if as_json else format_stats_markdown(summary)
    if output:
        output.write_text(content, encoding="utf-8")
    print(content)


@cli.command("check")
@click.option("--strict-labels", is_flag=True, help="Warn on uncommon beginner labels.")
def check(strict_labels: bool) -> None:
    """Validate and ensure README render succeeds."""
    ensure_valid(strict_labels=strict_labels)
    render_readme(output_path=Path("/tmp/README.preview.md"))
    print("check passed.")


if __name__ == "__main__":
    cli()
