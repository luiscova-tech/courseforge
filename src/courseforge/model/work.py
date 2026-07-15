from __future__ import annotations

from pydantic import Field

from .base import BaseModel
from .part import Part


class Work(BaseModel):
    """
    A publishable educational work.
    """

    title: str
    subtitle: str = ""
    description: str = ""
    author: str = ""
    parts: list[Part] = Field(default_factory=list)