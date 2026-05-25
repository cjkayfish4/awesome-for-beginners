from __future__ import annotations

from pathlib import Path

from afb.render import render_readme


def test_render_readme_writes_output(sample_data: dict, tmp_path: Path) -> None:
    output = tmp_path / "README.md"
    rendered = render_readme(sample_data, output_path=output)
    assert "Example repository used in unit tests" in rendered
    assert output.exists()
