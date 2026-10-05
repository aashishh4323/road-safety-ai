from datetime import datetime

from app.detection.base import BaseDetector
from app.schemas.detection import BoundingBox, DetectionResponse, SeatBeltAssociation


class SeatBeltDetector(BaseDetector):
    def __init__(self, model_path: str | None = None, confidence_threshold: float = 0.5):
        super().__init__(model_path=model_path, confidence_threshold=confidence_threshold)
        self._loaded = False

    def load_model(self) -> None:
        self._loaded = True

    def detect(self, frame: object, source_id: str, timestamp: datetime | None = None) -> list[DetectionResponse]:
        if not self._loaded:
            self.load_model()
        if frame is None:
            return []
        ts = timestamp or datetime.utcnow()
        return [
            DetectionResponse(
                id=f"det_seatbelt_{int(ts.timestamp() * 1000)}",
                class_name="occupant",
                confidence=self.confidence_threshold,
                bbox=BoundingBox(x1=40, y1=40, x2=120, y2=140),
                timestamp=ts,
                source_id=source_id,
                metadata={"source": "mock", "state": "unknown"},
            )
        ]

    def associate(self, occupant_id: str | None, vehicle_track_id: str | None, state: str = "unknown") -> SeatBeltAssociation:
        return SeatBeltAssociation(occupant_id=occupant_id, vehicle_track_id=vehicle_track_id, state=state)
