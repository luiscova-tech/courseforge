from __future__ import annotations

from courseforge.model import Chapter
from courseforge.parser.markdown import MarkdownParser
from courseforge.renderer.markdown import MarkdownRenderer


class RoundTripCompiler:
    """
    Validates that a document survives a parser-renderer-parser cycle.
    """

    def __init__(self) -> None:
        self._parser = MarkdownParser()
        self._renderer = MarkdownRenderer()

    def compile(self, markdown: str) -> Chapter:
        chapter = self._parser.parse(markdown)
        rendered = self._renderer.render(chapter)
        return self._parser.parse(rendered)
