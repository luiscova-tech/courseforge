from __future__ import annotations

from pydantic import Field

from .base import BaseModel
from .chapter import Chapter


class Part(BaseModel):
    """
    A Part groups related Chapters.
    """

    title: str
    chapters: list[Chapter] = Field(default_factory=list)