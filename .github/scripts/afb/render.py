from __future__ import annotations

from pathlib import Path

from jinja2 import Environment, FileSystemLoader

from afb.categories import build_category_groups
from afb.io import REPO_ROOT, load_data

TEMPLATE_DIR = REPO_ROOT / ".github"
TEMPLATE_NAME = "README-template.j2"
README_PATH = REPO_ROOT / "README.md"


def render_readme(data: dict | None = None, output_path: Path | None = None) -> str:
    payload = data if data is not None else load_data()
    categories, category_groups = build_category_groups(payload)

    env = Environment(loader=FileSystemLoader(TEMPLATE_DIR))
    template = env.get_template(TEMPLATE_NAME)
    rendered = template.render(
        category_groups=category_groups,
        categories=categories,
        sponsors=payload["sponsors"],
        data_version=payload.get("version", 1),
    )

    destination = output_path or README_PATH
    destination.write_text(rendered, encoding="utf-8")
    return rendered
