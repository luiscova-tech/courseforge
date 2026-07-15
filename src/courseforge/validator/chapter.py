from __future__ import annotations

from courseforge.model import Chapter

from .result import ValidationResult


class ChapterValidator:
    def validate(self, chapter: Chapter) -> ValidationResult:
        result = ValidationResult()

        if not chapter.title.strip():
            result.add_error("Chapter title cannot be empty.")

        return result