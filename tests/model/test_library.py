from courseforge.model import Library, Work


def test_library_has_title():
    library = Library(title="NAPLEX Library")

    assert library.title == "NAPLEX Library"


def test_library_defaults():
    library = Library(title="NAPLEX Library")

    assert library.description == ""
    assert library.version == "0.1.0"
    assert library.works == []


def test_library_can_store_works():
    library = Library(
        title="NAPLEX Library",
        works=[
            Work(title="Audio Companion"),
            Work(title="Workbook"),
        ],
    )

    assert len(library.works) == 2


def test_library_preserves_work_order():
    library = Library(
        title="NAPLEX Library",
        works=[
            Work(title="One"),
            Work(title="Two"),
        ],
    )

    assert library.works[0].title == "One"
    assert library.works[1].title == "Two"