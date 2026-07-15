from courseforge.model import Chapter, Node, Section
from courseforge.renderer.podcast import PodcastRenderer


def test_podcast_renderer_outputs_intro():
    chapter = Chapter(title="Hypertension")

    script = PodcastRenderer().render(chapter)

    assert "Welcome back" in script
    assert "Hypertension" in script


def test_podcast_renderer_outputs_sections():
    chapter = Chapter(
        title="Hypertension",
        sections=[
            Section(
                title="Overview",
                nodes=[
                    Node(
                        kind="paragraph",
                        content="Hypertension is a chronic elevation in blood pressure.",
                    )
                ],
            )
        ],
    )

    script = PodcastRenderer().render(chapter)

    assert "Overview" in script
    assert "Hypertension is a chronic elevation in blood pressure." in script
