from __future__ import annotations

import json
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parents[3]
DEFAULT_DATA_PATH = REPO_ROOT / "data.json"


def load_data(path: Path | None = None) -> dict[str, Any]:
    data_path = path or DEFAULT_DATA_PATH
    with data_path.open(encoding="utf-8") as handle:
        return json.load(handle)
