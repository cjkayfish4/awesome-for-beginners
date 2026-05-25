from __future__ import annotations

import json
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[3]
DATA_PATH = REPO_ROOT / "data.json"
SCHEMA_PATH = REPO_ROOT / "schema" / "data.schema.json"


@pytest.fixture
def repo_root() -> Path:
    return REPO_ROOT


@pytest.fixture
def sample_data() -> dict:
    return {
        "version": 1,
        "sponsors": [
            {
                "name": "Example Sponsor",
                "image": "https://example.com/sponsor.png",
                "link": "https://github.com/example",
            }
        ],
        "technologies": {
            "Python": "python",
            "Rust": "rust",
        },
        "repositories": [
            {
                "name": "demo",
                "link": "https://github.com/example/demo",
                "label": "good first issue",
                "technologies": ["Python"],
                "description": "Example repository used in unit tests for validation.",
            },
            {
                "name": "demo-rust",
                "link": "https://github.com/example/demo-rust",
                "technologies": ["Rust"],
                "description": "Second example without a label to exercise warning paths.",
            },
        ],
    }


@pytest.fixture
def production_data() -> dict:
    with DATA_PATH.open(encoding="utf-8") as handle:
        return json.load(handle)


@pytest.fixture
def schema() -> dict:
    with SCHEMA_PATH.open(encoding="utf-8") as handle:
        return json.load(handle)
