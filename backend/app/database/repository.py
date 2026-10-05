import json
from datetime import datetime

from sqlalchemy import and_, select
from sqlalchemy.orm import Session

from app.models.alert import Alert
from app.models.detection import Detection
from app.models.event import Event
from app.schemas.alert import AlertCreate
from app.schemas.detection import DetectionCreate
from app.schemas.event import EventCreate


class Repository:
    def __init__(self, db: Session):
        self.db = db

    def create_event(self, payload: EventCreate) -> Event:
        event = Event(
            id=payload.id or f"evt_{int(datetime.utcnow().timestamp() * 1000)}",
            event_type=payload.event_type,
            timestamp=payload.timestamp,
            source_id=payload.source_id,
            severity=payload.severity,
            confidence=payload.confidence,
            related_track_ids=",".join(payload.related_track_ids),
            description=payload.description,
            metadata_json=json.dumps(payload.metadata),
            status=payload.status,
        )
        self.db.add(event)
        self.db.commit()
        self.db.refresh(event)
        return event

    def list_events(
        self,
        skip: int = 0,
        limit: int = 50,
        event_type: str | None = None,
        severity: str | None = None,
        source_id: str | None = None,
        status: str | None = None,
    ) -> list[Event]:
        stmt = select(Event)
        filters = []
        if event_type:
            filters.append(Event.event_type == event_type)
        if severity:
            filters.append(Event.severity == severity)
        if source_id:
            filters.append(Event.source_id == source_id)
        if status:
            filters.append(Event.status == status)
        if filters:
            stmt = stmt.where(and_(*filters))
        stmt = stmt.order_by(Event.timestamp.desc()).offset(skip).limit(limit)
        return list(self.db.scalars(stmt))

    def get_event(self, event_id: str) -> Event | None:
        return self.db.get(Event, event_id)

    def create_alert(self, payload: AlertCreate) -> Alert:
        alert = Alert(
            id=payload.id or f"alt_{int(datetime.utcnow().timestamp() * 1000)}",
            event_id=payload.event_id,
            severity=payload.severity,
            title=payload.title,
            message=payload.message,
            timestamp=payload.timestamp,
            source=payload.source,
            status=payload.status,
            metadata_json=json.dumps(payload.metadata),
        )
        self.db.add(alert)
        self.db.commit()
        self.db.refresh(alert)
        return alert

    def list_alerts(self, skip: int = 0, limit: int = 50, status: str | None = None) -> list[Alert]:
        stmt = select(Alert)
        if status:
            stmt = stmt.where(Alert.status == status)
        stmt = stmt.order_by(Alert.timestamp.desc()).offset(skip).limit(limit)
        return list(self.db.scalars(stmt))

    def get_alert(self, alert_id: str) -> Alert | None:
        return self.db.get(Alert, alert_id)

    def update_alert_status(self, alert_id: str, status: str) -> Alert | None:
        alert = self.get_alert(alert_id)
        if not alert:
            return None
        alert.status = status
        self.db.add(alert)
        self.db.commit()
        self.db.refresh(alert)
        return alert

    def create_detection(self, payload: DetectionCreate) -> Detection:
        detection = Detection(
            id=payload.id,
            class_name=payload.class_name,
            confidence=payload.confidence,
            bbox=f"{payload.bbox.x1},{payload.bbox.y1},{payload.bbox.x2},{payload.bbox.y2}",
            timestamp=payload.timestamp,
            track_id=payload.track_id,
            source_id=payload.source_id,
            metadata_json=json.dumps(payload.metadata),
        )
        self.db.add(detection)
        self.db.commit()
        self.db.refresh(detection)
        return detection

    def list_detections(self, skip: int = 0, limit: int = 50) -> list[Detection]:
        stmt = select(Detection).order_by(Detection.timestamp.desc()).offset(skip).limit(limit)
        return list(self.db.scalars(stmt))

    def get_detection(self, detection_id: str) -> Detection | None:
        return self.db.get(Detection, detection_id)
