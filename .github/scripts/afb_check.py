#!/usr/bin/env python3
"""Run full local checks (validate + render dry-run)."""

from __future__ import annotations

import sys
from pathlib import Path

from afb.render import render_readme
from afb.validate import validate_data_detailed


def main() -> int:
    result = validate_data_detailed()
    for warning in result.warnings:
        print(f"warning: {warning}", file=sys.stderr)

    if result.errors:
        for error in result.errors:
            print(f"error: {error}", file=sys.stderr)
        return 1

    render_readme(output_path=Path("/tmp/README.preview.md"))
    print("check passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
