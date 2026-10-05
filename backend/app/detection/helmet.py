from datetime import datetime

from app.detection.base import BaseDetector
from app.schemas.detection import BoundingBox, DetectionResponse, HelmetAssociation


class HelmetDetector(BaseDetector):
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
                id=f"det_rider_{int(ts.timestamp() * 1000)}",
                class_name="rider",
                confidence=self.confidence_threshold,
                bbox=BoundingBox(x1=30, y1=30, x2=100, y2=140),
                timestamp=ts,
                source_id=source_id,
                metadata={"source": "mock", "state": "unknown"},
            )
        ]

    def associate_rider_and_helmet(self, rider_track_id: str, helmet_detection_id: str | None, state: str) -> HelmetAssociation:
        return HelmetAssociation(rider_track_id=rider_track_id, helmet_detection_id=helmet_detection_id, state=state)
