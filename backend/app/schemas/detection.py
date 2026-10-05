from datetime import datetime
from typing import Any

from pydantic import BaseModel, Field


class BoundingBox(BaseModel):
    x1: float
    y1: float
    x2: float
    y2: float


class DetectionBase(BaseModel):
    class_name: str
    confidence: float = Field(ge=0.0, le=1.0)
    bbox: BoundingBox
    timestamp: datetime
    track_id: str | None = None
    source_id: str
    metadata: dict[str, Any] = Field(default_factory=dict)


class DetectionCreate(DetectionBase):
    id: str


class DetectionResponse(DetectionBase):
    id: str


class PotholeDetection(DetectionResponse):
    severity_estimate: str | None = None


class HelmetAssociation(BaseModel):
    rider_track_id: str
    helmet_detection_id: str | None = None
    state: str = Field(pattern="^(helmet_detected|no_helmet|unknown)$")


class SeatBeltAssociation(BaseModel):
    occupant_id: str | None = None
    vehicle_track_id: str | None = None
    state: str = Field(pattern="^(belt_detected|belt_not_detected|unknown)$")
