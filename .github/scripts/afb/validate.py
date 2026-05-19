from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from jsonschema import Draft202012Validator
from jsonschema.exceptions import ValidationError

from afb.io import REPO_ROOT, load_data

SCHEMA_PATH = REPO_ROOT / "schema" / "data.schema.json"


def load_schema() -> dict[str, Any]:
    with SCHEMA_PATH.open(encoding="utf-8") as handle:
        return json.load(handle)


def validate_data(data: dict[str, Any] | None = None) -> list[str]:
    payload = data if data is not None else load_data()
    schema = load_schema()
    validator = Draft202012Validator(schema)
    errors: list[str] = []

    for error in sorted(validator.iter_errors(payload), key=lambda item: list(item.path)):
        path = ".".join(str(part) for part in error.path) or "<root>"
        errors.append(f"{path}: {error.message}")

    _validate_unique_repository_links(payload, errors)
    return errors


def _validate_unique_repository_links(data: dict[str, Any], errors: list[str]) -> None:
    seen: set[str] = set()
    for index, repository in enumerate(data.get("repositories", [])):
        link = repository.get("link")
        if not link:
            continue
        normalized = link.rstrip("/").lower()
        if normalized in seen:
            errors.append(f"repositories[{index}].link: duplicate repository link '{link}'")
        seen.add(normalized)
