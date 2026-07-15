from __future__ import annotations

from courseforge.model import Chapter

from .template_loader import TemplateLoader


class PodcastRenderer:
    """
    Renders a Chapter into a podcast script.
    """

    def __init__(self) -> None:
        self.template = TemplateLoader().load("podcast/default")

    def render(self, chapter: Chapter) -> str:
        lines: list[str] = []

        lines.extend(self.template["intro"])
        lines.append("")

        lines.append(
            self.template["topic"][0].format(title=chapter.title)
        )
        lines.append("")

        for section in chapter.sections:

            lines.append(
                self.template["section_intro"][0].format(
                    section=section.title
                )
            )
            lines.append("")

            for node in section.nodes:

                if node.kind == "paragraph":
                    lines.append(node.content)
                    lines.append("")

        lines.append(self.template["outro"][0])
        lines.append(self.template["outro"][1])

        return "\n".join(lines).rstrip() + "\n"