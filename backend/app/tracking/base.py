from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from datetime import datetime

from app.schemas.detection import BoundingBox, DetectionResponse


@dataclass
class TrackedVehicle:
    track_id: str
    class_name: str
    current_bbox: BoundingBox
    previous_positions: list[tuple[float, float]] = field(default_factory=list)
    pixel_velocity: float | None = None
    direction: str | None = None
    timestamp: datetime = field(default_factory=datetime.utcnow)
    confidence: float = 0.0


class BaseTracker(ABC):
    @abstractmethod
    def update(self, detections: list[DetectionResponse], timestamp: datetime | None = None) -> list[TrackedVehicle]:
        pass
