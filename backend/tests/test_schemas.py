from datetime import datetime

import pytest
from pydantic import ValidationError

from app.schemas.detection import BoundingBox, DetectionCreate


def test_detection_schema_validation_success():
    detection = DetectionCreate(
        id="det_1",
        class_name="car",
        confidence=0.5,
        bbox=BoundingBox(x1=1, y1=2, x2=3, y2=4),
        timestamp=datetime.utcnow(),
        source_id="camera_1",
    )
    assert detection.class_name == "car"


def test_detection_schema_rejects_invalid_confidence():
    with pytest.raises(ValidationError):
        DetectionCreate(
            id="det_2",
            class_name="car",
            confidence=1.5,
            bbox=BoundingBox(x1=1, y1=2, x2=3, y2=4),
            timestamp=datetime.utcnow(),
            source_id="camera_1",
        )
