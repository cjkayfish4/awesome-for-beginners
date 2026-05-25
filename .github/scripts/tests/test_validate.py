from __future__ import annotations

from afb.validate import validate_data_detailed


def test_sample_data_is_valid(sample_data: dict) -> None:
    result = validate_data_detailed(sample_data)
    assert result.ok
    assert not result.errors


def test_duplicate_links_are_errors(sample_data: dict) -> None:
    sample_data["repositories"].append(
        {
            "name": "duplicate",
            "link": "https://github.com/example/demo",
            "label": "good first issue",
            "technologies": ["Python"],
            "description": "Duplicate link should fail validation with a clear error.",
        }
    )
    result = validate_data_detailed(sample_data)
    assert not result.ok
    assert any("duplicate" in error for error in result.errors)


def test_missing_label_emits_warning(sample_data: dict) -> None:
    result = validate_data_detailed(sample_data)
    assert any("missing label" in warning for warning in result.warnings)


def test_production_data_passes_validation(production_data: dict) -> None:
    result = validate_data_detailed(production_data)
    assert result.ok, result.errors
