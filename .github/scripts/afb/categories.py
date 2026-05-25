from __future__ import annotations

from typing import Any


def new_technology_bucket(technology: str) -> dict[str, Any]:
    return {"link_id": technology.lower(), "entries": []}


def build_category_groups(data: dict[str, Any]) -> tuple[list[dict[str, Any]], dict[str, list[dict[str, Any]]]]:
    technologies: dict[str, dict[str, Any]] = {
        name: {"link_id": slug, "entries": []}
        for name, slug in data["technologies"].items()
    }

    for repository in data["repositories"]:
        for technology in repository["technologies"]:
            if technology not in technologies:
                technologies[technology] = new_technology_bucket(technology)
            technologies[technology]["entries"].append(repository)

    categories: list[dict[str, Any]] = []
    for title, bucket in technologies.items():
        categories.append(
            {
                "title": title,
                "link_id": bucket["link_id"],
                "entries": sorted(bucket["entries"], key=lambda entry: entry["name"].upper()),
            }
        )

    categories.sort(key=lambda category: category["title"].upper())

    category_groups: dict[str, list[dict[str, Any]]] = {"Misc": []}
    for category in categories:
        first_char = category["title"][0].upper()
        if first_char.isalpha():
            category_groups.setdefault(first_char, []).append(category)
        else:
            category_groups["Misc"].append(category)

    return categories, category_groups
