from pathlib import Path

import yaml


def test_default_template_exists():
    path = Path("templates/podcast/default.yaml")

    assert path.exists()


def test_default_template_has_required_sections():
    data = yaml.safe_load(Path("templates/podcast/default.yaml").read_text())

    assert "intro" in data
    assert "topic" in data
    assert "section_intro" in data
    assert "outro" in data
