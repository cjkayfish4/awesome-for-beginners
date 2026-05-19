#!/usr/bin/env python3
"""Validate data.json against schema/data.schema.json."""

from __future__ import annotations

import sys

from afb.validate import validate_data


def main() -> int:
    errors = validate_data()
    if not errors:
        print("data.json is valid.")
        return 0

    print("data.json validation failed:", file=sys.stderr)
    for error in errors:
        print(f"  - {error}", file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
