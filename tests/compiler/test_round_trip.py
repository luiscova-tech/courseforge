from courseforge.parser.markdown import MarkdownParser
from courseforge.renderer.markdown import MarkdownRenderer


def test_markdown_round_trip():
    source = """
# Hypertension

## Overview

This is hypertension.
"""

    parser = MarkdownParser()
    renderer = MarkdownRenderer()

    chapter = parser.parse(source)
    rendered = renderer.render(chapter)
    chapter2 = parser.parse(rendered)

    assert renderer.render(chapter) == renderer.render(chapter2)