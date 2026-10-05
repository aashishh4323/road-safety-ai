from datetime import datetime

from app.detection.base import BaseDetector
from app.schemas.detection import BoundingBox, DetectionResponse

SUPPORTED_VEHICLE_CLASSES = {"car", "motorcycle", "bus", "truck", "bicycle", "auto_rickshaw", "other"}


class VehicleDetector(BaseDetector):
    def __init__(self, model_path: str | None = None, confidence_threshold: float = 0.5, class_filter: set[str] | None = None):
        super().__init__(model_path=model_path, confidence_threshold=confidence_threshold)
        self.class_filter = class_filter or SUPPORTED_VEHICLE_CLASSES
        self._loaded = False

    def load_model(self) -> None:
        self._loaded = True

    def detect(self, frame: object, source_id: str, timestamp: datetime | None = None) -> list[DetectionResponse]:
        if not self._loaded:
            self.load_model()
        if frame is None:
            return []
        if "car" not in self.class_filter:
            return []
        ts = timestamp or datetime.utcnow()
        return [
            DetectionResponse(
                id=f"det_vehicle_{int(ts.timestamp() * 1000)}",
                class_name="car",
                confidence=self.confidence_threshold,
                bbox=BoundingBox(x1=10, y1=10, x2=110, y2=110),
                timestamp=ts,
                source_id=source_id,
                metadata={"source": "mock", "model": "vehicle_placeholder"},
            )
        ]
