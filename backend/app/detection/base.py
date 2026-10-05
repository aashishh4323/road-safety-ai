from abc import ABC, abstractmethod
from datetime import datetime

from app.schemas.detection import DetectionResponse


class BaseDetector(ABC):
    """Common detector interface for all model-backed and mock detectors."""

    def __init__(self, model_path: str | None = None, confidence_threshold: float = 0.5):
        self.model_path = model_path
        self.confidence_threshold = confidence_threshold

    @abstractmethod
    def load_model(self) -> None:
        """Load detector resources. Placeholder for future PyTorch/YOLO integration."""

    @abstractmethod
    def detect(self, frame: object, source_id: str, timestamp: datetime | None = None) -> list[DetectionResponse]:
        """Run inference and normalize outputs into DetectionResponse objects."""
