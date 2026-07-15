from __future__ import annotations

from courseforge.model import Chapter, Node, Section


class MarkdownParser:
    """
    Minimal Markdown parser.

    Version 0.1

    Supports:
    - H1 -> Chapter
    - H2 -> Section
    - Paragraph -> Node(kind="paragraph")
    """

    def parse(self, markdown: str) -> Chapter:
        chapter = Chapter(title="")

        current_section: Section | None = None

        for raw_line in markdown.strip().splitlines():

            line = raw_line.strip()

            if not line:
                continue

            if line.startswith("# "):
                chapter.title = line.removeprefix("# ").strip()
                continue

            if line.startswith("## "):
                current_section = Section(
                    title=line.removeprefix("## ").strip()
                )
                chapter.sections.append(current_section)
                continue

            if current_section is not None:
                current_section.nodes.append(
                    Node(
                        kind="paragraph",
                        content=line,
                    )
                )

        return chapter