from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from jsonschema import Draft202012Validator

from afb.exceptions import SchemaLoadError, ValidationFailed
from afb.io import REPO_ROOT, load_data
from afb.links import collect_link_warnings, normalize_repository_link

SCHEMA_PATH = REPO_ROOT / "schema" / "data.schema.json"
KNOWN_BEGINNER_LABELS = {
    "good first issue",
    "good-first-issue",
    "first-timers-only",
    "help wanted",
    "low-hanging-fruit",
    "good first bug",
    "good-first-bug",
}


@dataclass(frozen=True)
class ValidationResult:
    errors: list[str]
    warnings: list[str]

    @property
    def ok(self) -> bool:
        return not self.errors


def load_schema() -> dict[str, Any]:
    try:
        with SCHEMA_PATH.open(encoding="utf-8") as handle:
            return json.load(handle)
    except OSError as exc:
        raise SchemaLoadError(f"Unable to read schema at {SCHEMA_PATH}") from exc
    except json.JSONDecodeError as exc:
        raise SchemaLoadError("schema/data.schema.json contains invalid JSON") from exc


def validate_data(data: dict[str, Any] | None = None, *, strict_labels: bool = False) -> list[str]:
    result = validate_data_detailed(data, strict_labels=strict_labels)
    return result.errors


def validate_data_detailed(
    data: dict[str, Any] | None = None,
    *,
    strict_labels: bool = False,
) -> ValidationResult:
    payload = data if data is not None else load_data()
    schema = load_schema()
    validator = Draft202012Validator(schema)
    errors: list[str] = []
    warnings: list[str] = []

    for error in sorted(validator.iter_errors(payload), key=lambda item: list(item.path)):
        path = ".".join(str(part) for part in error.path) or "<root>"
        errors.append(f"{path}: {error.message}")

    _validate_unique_repository_links(payload, errors)
    _validate_technology_references(payload, errors)
    _collect_repository_warnings(payload, warnings, strict_labels=strict_labels)
    return ValidationResult(errors=errors, warnings=warnings)


def ensure_valid(data: dict[str, Any] | None = None, *, strict_labels: bool = False) -> ValidationResult:
    result = validate_data_detailed(data, strict_labels=strict_labels)
    if not result.ok:
        raise ValidationFailed(result.errors)
    return result


def _validate_unique_repository_links(data: dict[str, Any], errors: list[str]) -> None:
    seen: set[str] = set()
    for index, repository in enumerate(data.get("repositories", [])):
        link = repository.get("link")
        if not link:
            continue
        normalized = normalize_repository_link(link)
        if normalized in seen:
            errors.append(f"repositories[{index}].link: duplicate repository link '{link}'")
        seen.add(normalized)


def _validate_technology_references(data: dict[str, Any], errors: list[str]) -> None:
    for index, repository in enumerate(data.get("repositories", [])):
        for technology in repository.get("technologies", []):
            if not str(technology).strip():
                errors.append(f"repositories[{index}].technologies: empty technology name")


def _collect_repository_warnings(
    data: dict[str, Any],
    warnings: list[str],
    *,
    strict_labels: bool,
) -> None:
    for index, repository in enumerate(data.get("repositories", [])):
        warnings.extend(collect_link_warnings(repository, index))

        label = repository.get("label")
        if not label:
            warnings.append(f"repositories[{index}].label: missing label")
            continue

        normalized = label.strip().lower()
        if strict_labels and normalized not in KNOWN_BEGINNER_LABELS:
            warnings.append(
                f"repositories[{index}].label: '{label}' is not a commonly recognized beginner label"
            )
