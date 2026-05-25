#!/usr/bin/env python3
"""Print repository statistics for data.json."""

from afb.io import load_data
from afb.report import format_stats_markdown
from afb.stats import build_repository_stats


def main() -> None:
    stats = build_repository_stats(load_data())
    print(format_stats_markdown(stats))


if __name__ == "__main__":
    main()
