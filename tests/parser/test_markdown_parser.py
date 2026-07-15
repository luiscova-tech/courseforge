from courseforge.model import Chapter
from courseforge.parser.markdown import MarkdownParser


def test_parser_returns_chapter():
    markdown = "# Hypertension"

    chapter = MarkdownParser().parse(markdown)

    assert isinstance(chapter, Chapter)


def test_parser_sets_title():
    markdown = "# Hypertension"

    chapter = MarkdownParser().parse(markdown)

    assert chapter.title == "Hypertension"


def test_parser_creates_sections():
    markdown = """
# Hypertension

## Overview

This is hypertension.
"""

    chapter = MarkdownParser().parse(markdown)

    assert len(chapter.sections) == 1
    assert chapter.sections[0].title == "Overview"


def test_parser_creates_paragraph_node():
    markdown = """
# Hypertension

## Overview

This is hypertension.
"""

    chapter = MarkdownParser().parse(markdown)

    assert len(chapter.sections[0].nodes) == 1
    assert chapter.sections[0].nodes[0].kind == "paragraph"
    assert chapter.sections[0].nodes[0].content == "This is hypertension."