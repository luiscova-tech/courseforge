from courseforge.model import Chapter, Part


def test_part_has_title():
    part = Part(title="Cardiology")

    assert part.title == "Cardiology"


def test_part_starts_with_no_chapters():
    part = Part(title="Cardiology")

    assert part.chapters == []


def test_part_can_store_chapters():
    part = Part(
        title="Cardiology",
        chapters=[
            Chapter(title="Hypertension"),
            Chapter(title="Heart Failure"),
        ],
    )

    assert len(part.chapters) == 2


def test_part_preserves_chapter_order():
    part = Part(
        title="Cardiology",
        chapters=[
            Chapter(title="One"),
            Chapter(title="Two"),
        ],
    )

    assert part.chapters[0].title == "One"
    assert part.chapters[1].title == "Two"