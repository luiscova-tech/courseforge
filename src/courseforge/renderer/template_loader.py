from __future__ import annotations

from pathlib import Path

import yaml


class TemplateLoader:
    """
    Loads renderer templates.
    """

    def __init__(self, root: Path | None = None) -> None:
        self.root = root or Path("templates")

    def load(self, name: str) -> dict:
        path = self.root / f"{name}.yaml"

        return yaml.safe_load(path.read_text(encoding="utf-8"))
