from datetime import datetime
from typing import Literal

from pydantic import BaseModel, Field


class Issue(BaseModel):
    provider: Literal["github", "gitlab"]
    repo: str
    number: int
    title: str
    body: str | None
    state: Literal["open", "closed"]
    labels: list[str] = Field(default_factory=list)
    author: str
    assignees: list[str] = Field(default_factory=list)
    created_at: datetime
    updated_at: datetime
    closed_at: datetime | None
    url: str
