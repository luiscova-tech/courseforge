from courseforge.model import Part, Work


def test_work_has_title():
    work = Work(title="NAPLEX Audio Companion")

    assert work.title == "NAPLEX Audio Companion"


def test_work_defaults():
    work = Work(title="NAPLEX Audio Companion")

    assert work.subtitle == ""
    assert work.description == ""
    assert work.author == ""
    assert work.parts == []


def test_work_can_store_parts():
    work = Work(
        title="NAPLEX Audio Companion",
        parts=[
            Part(title="Foundations"),
            Part(title="Cardiology"),
        ],
    )

    assert len(work.parts) == 2


def test_work_preserves_part_order():
    work = Work(
        title="NAPLEX Audio Companion",
        parts=[
            Part(title="One"),
            Part(title="Two"),
        ],
    )

    assert work.parts[0].title == "One"
    assert work.parts[1].title == "Two"