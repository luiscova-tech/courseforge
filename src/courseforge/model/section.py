from __future__ import annotations

from pydantic import Field

from .base import BaseModel
from .node import Node


class Section(BaseModel):
    """
    A logical grouping of Nodes.
    """

    title: str
    nodes: list[Node] = Field(default_factory=list)