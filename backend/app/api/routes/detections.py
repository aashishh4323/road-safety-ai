from datetime import datetime
import json

from fastapi import APIRouter, Depends, HTTPException, Query

from app.api.dependencies import get_repository
from app.database.repository import Repository
from app.schemas.detection import BoundingBox, DetectionCreate, DetectionResponse

router = APIRouter(prefix="/api/detections", tags=["detections"])


@router.get("", response_model=list[DetectionResponse])
def list_detections(skip: int = Query(default=0, ge=0), limit: int = Query(default=50, ge=1, le=200), repository: Repository = Depends(get_repository)):
    records = repository.list_detections(skip=skip, limit=limit)
    results = []
    for record in records:
        x1, y1, x2, y2 = [float(v) for v in record.bbox.split(",")]
        results.append(
            DetectionResponse(
                id=record.id,
                class_name=record.class_name,
                confidence=record.confidence,
                bbox=BoundingBox(x1=x1, y1=y1, x2=x2, y2=y2),
                timestamp=record.timestamp,
                track_id=record.track_id,
                source_id=record.source_id,
                metadata=json.loads(record.metadata_json),
            )
        )
    return results


@router.get("/{detection_id}", response_model=DetectionResponse)
def get_detection(detection_id: str, repository: Repository = Depends(get_repository)):
    record = repository.get_detection(detection_id)
    if not record:
        raise HTTPException(status_code=404, detail="Detection not found")
    x1, y1, x2, y2 = [float(v) for v in record.bbox.split(",")]
    return DetectionResponse(
        id=record.id,
        class_name=record.class_name,
        confidence=record.confidence,
        bbox=BoundingBox(x1=x1, y1=y1, x2=x2, y2=y2),
        timestamp=record.timestamp,
        track_id=record.track_id,
        source_id=record.source_id,
        metadata=json.loads(record.metadata_json),
    )


@router.post("", response_model=DetectionResponse)
def create_detection(payload: DetectionCreate, repository: Repository = Depends(get_repository)):
    record = repository.create_detection(payload)
    return DetectionResponse(
        id=record.id,
        class_name=record.class_name,
        confidence=record.confidence,
        bbox=payload.bbox,
        timestamp=record.timestamp,
        track_id=record.track_id,
        source_id=record.source_id,
        metadata=payload.metadata,
    )
