#!/usr/bin/env python3
"""Validate data.json against schema/data.schema.json."""

from __future__ import annotations

import sys

from afb.validate import validate_data_detailed


def main() -> int:
    result = validate_data_detailed()
    for warning in result.warnings:
        print(f"warning: {warning}", file=sys.stderr)

    if result.errors:
        print("data.json validation failed:", file=sys.stderr)
        for error in result.errors:
            print(f"  - {error}", file=sys.stderr)
        return 1

    print("data.json is valid.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
