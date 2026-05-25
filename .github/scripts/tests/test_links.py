from __future__ import annotations

from afb.links import has_tracking_query, normalize_repository_link, parse_github_repository


def test_parse_github_repository() -> None:
    assert parse_github_repository("https://github.com/owner/repo") == ("owner", "repo")
    assert parse_github_repository("https://github.com/owner/repo/") == ("owner", "repo")


def test_normalize_repository_link() -> None:
    assert (
        normalize_repository_link("https://github.com/Owner/Repo/")
        == "https://github.com/owner/repo"
    )


def test_tracking_query_detection() -> None:
    assert has_tracking_query("https://github.com/o/r?utm_source=newsletter")
    assert not has_tracking_query("https://github.com/o/r")
