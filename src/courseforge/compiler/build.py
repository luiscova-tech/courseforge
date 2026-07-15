from __future__ import annotations

from pathlib import Path

from courseforge.model import Chapter
from courseforge.parser.markdown import MarkdownParser
from courseforge.renderer.markdown import MarkdownRenderer
from courseforge.validator.chapter import ChapterValidator


class Builder:
    """
    Executes the CourseForge build pipeline.
    """

    def build(self, path: Path) -> Chapter:
        markdown = path.read_text(encoding="utf-8")

        parser = MarkdownParser()
        validator = ChapterValidator()
        renderer = MarkdownRenderer()

        chapter = parser.parse(markdown)

        result = validator.validate(chapter)

        if not result.is_valid:
            raise ValueError(result.errors)

        renderer.render(chapter)

        return chapter
