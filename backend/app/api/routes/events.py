from datetime import datetime

from fastapi import APIRouter, Depends, HTTPException, Query

from app.api.dependencies import get_event_service, get_repository
from app.database.repository import Repository
from app.events.service import EventService
from app.schemas.event import EventCreate, EventResponse

router = APIRouter(prefix="/api/events", tags=["events"])


@router.get("", response_model=list[EventResponse])
def list_events(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=50, ge=1, le=200),
    event_type: str | None = None,
    severity: str | None = None,
    source_id: str | None = None,
    status: str | None = None,
    start_date: datetime | None = None,
    end_date: datetime | None = None,
    service: EventService = Depends(get_event_service),
):
    events = service.list_events(skip=skip, limit=limit, event_type=event_type, severity=severity, source_id=source_id, status=status)
    if start_date:
        events = [event for event in events if event.timestamp >= start_date]
    if end_date:
        events = [event for event in events if event.timestamp <= end_date]
    return events


@router.get("/{event_id}", response_model=EventResponse)
def get_event(event_id: str, repository: Repository = Depends(get_repository)):
    record = repository.get_event(event_id)
    if not record:
        raise HTTPException(status_code=404, detail="Event not found")
    return EventResponse(
        id=record.id,
        event_type=record.event_type,
        timestamp=record.timestamp,
        source_id=record.source_id,
        severity=record.severity,
        confidence=record.confidence,
        related_track_ids=record.related_track_ids.split(",") if record.related_track_ids else [],
        description=record.description,
        metadata={},
        status=record.status,
    )


@router.post("", response_model=EventResponse, status_code=201)
def create_event(payload: EventCreate, service: EventService = Depends(get_event_service)):
    return service.create_event(payload)
