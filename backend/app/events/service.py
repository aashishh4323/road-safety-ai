import json
from datetime import datetime

from app.database.repository import Repository
from app.schemas.event import EventCreate, EventResponse


class EventService:
    def __init__(self, repository: Repository):
        self.repository = repository

    def create_event(self, payload: EventCreate) -> EventResponse:
        if not payload.id:
            payload.id = f"evt_{int(datetime.utcnow().timestamp() * 1000)}"
        record = self.repository.create_event(payload)
        return EventResponse(
            id=record.id,
            event_type=record.event_type,
            timestamp=record.timestamp,
            source_id=record.source_id,
            severity=record.severity,
            confidence=record.confidence,
            related_track_ids=record.related_track_ids.split(",") if record.related_track_ids else [],
            description=record.description,
            metadata=json.loads(record.metadata_json),
            status=record.status,
        )

    def list_events(self, **kwargs) -> list[EventResponse]:
        records = self.repository.list_events(**kwargs)
        return [
            EventResponse(
                id=record.id,
                event_type=record.event_type,
                timestamp=record.timestamp,
                source_id=record.source_id,
                severity=record.severity,
                confidence=record.confidence,
                related_track_ids=record.related_track_ids.split(",") if record.related_track_ids else [],
                description=record.description,
                metadata=json.loads(record.metadata_json),
                status=record.status,
            )
            for record in records
        ]
