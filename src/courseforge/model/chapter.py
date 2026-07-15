from __future__ import annotations

from pydantic import Field

from .base import BaseModel
from .section import Section


class Chapter(BaseModel):
    """
    A Chapter groups related Sections.
    """

    title: str
    summary: str = ""
    sections: list[Section] = Field(default_factory=list)