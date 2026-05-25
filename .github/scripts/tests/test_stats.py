from __future__ import annotations

from afb.stats import build_repository_stats


def test_build_repository_stats(sample_data: dict) -> None:
    stats = build_repository_stats(sample_data)
    assert stats["repository_count"] == 2
    assert stats["missing_label_count"] == 1
    assert stats["link_hosts"]["github.com"] == 2
