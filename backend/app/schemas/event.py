from datetime import datetime
from typing import Any

from pydantic import BaseModel, Field


class EventBase(BaseModel):
    event_type: str
    timestamp: datetime
    source_id: str
    severity: str
    confidence: float | None = Field(default=None, ge=0.0, le=1.0)
    related_track_ids: list[str] = Field(default_factory=list)
    description: str = ""
    metadata: dict[str, Any] = Field(default_factory=dict)
    status: str = "open"


class EventCreate(EventBase):
    id: str | None = None


class EventResponse(EventBase):
    id: str
