from courseforge.model import Chapter
from courseforge.validator.chapter import ChapterValidator


def test_valid_chapter():
    chapter = Chapter(title="Hypertension")

    result = ChapterValidator().validate(chapter)

    assert result.is_valid


def test_empty_title_is_invalid():
    chapter = Chapter(title="")

    result = ChapterValidator().validate(chapter)

    assert not result.is_valid
    assert len(result.errors) == 1


def test_whitespace_title_is_invalid():
    chapter = Chapter(title="   ")

    result = ChapterValidator().validate(chapter)

    assert not result.is_valid
