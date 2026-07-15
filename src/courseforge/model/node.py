from __future__ import annotations

from .base import BaseModel


class Node(BaseModel):
    """
    The smallest meaningful unit of educational content.
    """

    kind: str
    content: str