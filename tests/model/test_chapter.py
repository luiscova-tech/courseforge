from courseforge.model import Chapter, Section


def test_chapter_has_title():
    chapter = Chapter(title="Hypertension")

    assert chapter.title == "Hypertension"


def test_chapter_summary_defaults_to_empty():
    chapter = Chapter(title="Hypertension")

    assert chapter.summary == ""


def test_chapter_starts_with_no_sections():
    chapter = Chapter(title="Hypertension")

    assert chapter.sections == []


def test_chapter_can_store_sections():
    chapter = Chapter(
        title="Hypertension",
        sections=[
            Section(title="Overview"),
            Section(title="Treatment"),
        ],
    )

    assert len(chapter.sections) == 2
