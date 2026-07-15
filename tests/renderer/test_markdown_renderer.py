from courseforge.model import Chapter, Node, Section
from courseforge.renderer.markdown import MarkdownRenderer


def test_renderer_outputs_chapter_title():
    chapter = Chapter(title="Hypertension")

    markdown = MarkdownRenderer().render(chapter)

    assert "# Hypertension" in markdown


def test_renderer_outputs_section_title():
    chapter = Chapter(
        title="Hypertension",
        sections=[
            Section(title="Overview"),
        ],
    )

    markdown = MarkdownRenderer().render(chapter)

    assert "## Overview" in markdown


def test_renderer_outputs_paragraph():
    chapter = Chapter(
        title="Hypertension",
        sections=[
            Section(
                title="Overview",
                nodes=[
                    Node(
                        kind="paragraph",
                        content="This is hypertension.",
                    )
                ],
            )
        ],
    )

    markdown = MarkdownRenderer().render(chapter)

    assert "This is hypertension." in markdown


def test_renderer_round_trip():
    source = """
# Hypertension

## Overview

This is hypertension.
"""

    from courseforge.parser.markdown import MarkdownParser

    chapter = MarkdownParser().parse(source)

    markdown = MarkdownRenderer().render(chapter)

    assert "# Hypertension" in markdown
    assert "## Overview" in markdown
    assert "This is hypertension." in markdown