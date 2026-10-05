from datetime import datetime
from typing import Any

from pydantic import BaseModel, Field


class AlertBase(BaseModel):
    event_id: str
    severity: str
    title: str
    message: str
    timestamp: datetime
    source: str
    status: str = Field(pattern="^(generated|acknowledged|resolved|dismissed)$")
    metadata: dict[str, Any] = Field(default_factory=dict)


class AlertCreate(AlertBase):
    id: str | None = None


class AlertResponse(AlertBase):
    id: str
