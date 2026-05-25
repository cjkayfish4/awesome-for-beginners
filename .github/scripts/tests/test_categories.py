from __future__ import annotations

from afb.categories import build_category_groups


def test_build_category_groups_orders_entries(sample_data: dict) -> None:
    categories, groups = build_category_groups(sample_data)
    assert categories[0]["title"] in {"Python", "Rust"}
    assert "P" in groups or "R" in groups
    python_bucket = next(item for item in categories if item["title"] == "Python")
    assert python_bucket["entries"][0]["name"] == "demo"


def test_unknown_technology_creates_bucket(sample_data: dict) -> None:
    sample_data["repositories"][0]["technologies"].append("Zig")
    categories, _ = build_category_groups(sample_data)
    titles = {category["title"] for category in categories}
    assert "Zig" in titles
