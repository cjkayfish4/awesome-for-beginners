from __future__ import annotations

import re
from typing import Any
from urllib.parse import urlparse

TRACKING_QUERY_PREFIXES = ("utm_", "ref", "source", "mc_cid", "mc_eid")
GITHUB_REPO_PATTERN = re.compile(
    r"^https://github\.com/(?P<owner>[^/]+)/(?P<repo>[^/]+)/?$",
    re.IGNORECASE,
)


def normalize_repository_link(link: str) -> str:
    return link.rstrip("/").lower()


def parse_github_repository(link: str) -> tuple[str, str] | None:
    match = GITHUB_REPO_PATTERN.match(link.strip())
    if not match:
        return None
    return match.group("owner"), match.group("repo")


def has_tracking_query(link: str) -> bool:
    parsed = urlparse(link)
    for key in parsed.query.split("&"):
        if not key:
            continue
        name = key.split("=", 1)[0].lower()
        if name.startswith(TRACKING_QUERY_PREFIXES):
            return True
    return False


def collect_link_warnings(repository: dict[str, Any], index: int) -> list[str]:
    warnings: list[str] = []
    link = repository.get("link", "")
    if not link:
        return warnings

    if has_tracking_query(link):
        warnings.append(
            f"repositories[{index}].link: tracking query parameters are discouraged ({link})"
        )

    if link.startswith("https://github.com") and parse_github_repository(link) is None:
        warnings.append(
            f"repositories[{index}].link: GitHub URLs should be owner/repo only ({link})"
        )

    return warnings
