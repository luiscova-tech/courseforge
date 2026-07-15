from __future__ import annotations

from pydantic import Field

from .base import BaseModel
from .work import Work


class Library(BaseModel):
    """
    Root container for educational content.
    """

    title: str
    description: str = ""
    version: str = "0.1.0"
    works: list[Work] = Field(default_factory=list)