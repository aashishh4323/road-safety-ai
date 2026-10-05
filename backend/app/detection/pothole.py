from datetime import datetime

from app.detection.base import BaseDetector
from app.schemas.detection import BoundingBox, PotholeDetection


class PotholeDetector(BaseDetector):
    def __init__(self, model_path: str | None = None, confidence_threshold: float = 0.5, default_severity: str = "unknown"):
        super().__init__(model_path=model_path, confidence_threshold=confidence_threshold)
        self.default_severity = default_severity
        self._loaded = False

    def load_model(self) -> None:
        self._loaded = True

    def detect(self, frame: object, source_id: str, timestamp: datetime | None = None) -> list[PotholeDetection]:
        if not self._loaded:
            self.load_model()
        if frame is None:
            return []
        ts = timestamp or datetime.utcnow()
        return [
            PotholeDetection(
                id=f"det_pothole_{int(ts.timestamp() * 1000)}",
                class_name="pothole",
                confidence=self.confidence_threshold,
                bbox=BoundingBox(x1=20, y1=20, x2=90, y2=90),
                timestamp=ts,
                source_id=source_id,
                severity_estimate=self.default_severity,
                metadata={"source": "mock", "model": "pothole_placeholder"},
            )
        ]
