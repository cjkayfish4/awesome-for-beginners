#!/usr/bin/env python3
"""Regenerate README.md from data.json and the Jinja template."""

from afb.render import render_readme


def main() -> None:
    render_readme()
    print("README.md updated.")


if __name__ == "__main__":
    main()
