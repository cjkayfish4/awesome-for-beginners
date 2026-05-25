from __future__ import annotations

from collections import Counter
from typing import Any

from afb.links import parse_github_repository


def build_repository_stats(data: dict[str, Any]) -> dict[str, Any]:
    repositories = data.get("repositories", [])
    labels = Counter()
    technologies = Counter()
    hosts = Counter()
    missing_labels = 0

    for repository in repositories:
        label = repository.get("label")
        if label:
            labels[label] += 1
        else:
            missing_labels += 1

        for technology in repository.get("technologies", []):
            technologies[technology] += 1

        link = repository.get("link", "")
        parsed = parse_github_repository(link)
        if parsed:
            hosts["github.com"] += 1
        elif link.startswith("https://gitlab.com"):
            hosts["gitlab.com"] += 1
        else:
            hosts["other"] += 1

    return {
        "version": data.get("version", 1),
        "repository_count": len(repositories),
        "sponsor_count": len(data.get("sponsors", [])),
        "technology_slug_count": len(data.get("technologies", {})),
        "missing_label_count": missing_labels,
        "top_labels": labels.most_common(10),
        "top_technologies": technologies.most_common(10),
        "link_hosts": dict(hosts),
    }
