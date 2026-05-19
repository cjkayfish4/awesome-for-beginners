from __future__ import annotations

import sys
from urllib.parse import quote

import click
import requests

DEFAULT_TIMEOUT_SECONDS = 30


def build_search_url(repo_owner: str, repo_name: str, search_params: tuple[tuple[str, str], ...]) -> str:
    query_parts = [
        "is:issue",
        "state:open",
        f"repo:{repo_owner}/{repo_name}",
    ]
    for search_param, value in search_params:
        query_parts.append(f'{search_param}:"{value}"')

    query = quote(" ".join(query_parts), safe=":/")
    return f"https://api.github.com/search/issues?q={query}"


def get_open_issues(
    repo_owner: str,
    repo_name: str,
    search_params: tuple[tuple[str, str], ...],
) -> int:
    api_url = build_search_url(repo_owner, repo_name, search_params)
    response = requests.get(api_url, timeout=DEFAULT_TIMEOUT_SECONDS)
    if response.status_code != 200:
        print(f"HTTP error {response.status_code}: {response.text}", file=sys.stderr)
        raise SystemExit(1)

    data = response.json()
    return int(data["total_count"])


@click.command()
@click.argument("repo_owner")
@click.argument("repo_name")
@click.option(
    "-p",
    "--search-param",
    "search_params",
    type=(str, str),
    multiple=True,
    help='GitHub search filter parameters, e.g. `-p label "good first issue"`',
)
def cghi(repo_owner: str, repo_name: str, search_params: tuple[tuple[str, str], ...]) -> None:
    """Count open GitHub issues for a repository."""
    total = get_open_issues(repo_owner, repo_name, search_params)
    print(total)


if __name__ == "__main__":
    cghi()
