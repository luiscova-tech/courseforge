from __future__ import annotations

from courseforge.model import Chapter


class MarkdownRenderer:
    """
    Minimal Markdown renderer.

    Version 0.1
    """

    def render(self, chapter: Chapter) -> str:
        lines: list[str] = [f"# {chapter.title}", ""]

        for section in chapter.sections:
            lines.append(f"## {section.title}")
            lines.append("")

            for node in section.nodes:
                if node.kind == "paragraph":
                    lines.append(node.content)
                    lines.append("")

        return "\n".join(lines).rstrip() + "\n"