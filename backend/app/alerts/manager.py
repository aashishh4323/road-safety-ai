from datetime import datetime, timedelta

from app.schemas.alert import AlertCreate, AlertResponse


class AlertManager:
    def __init__(self, cooldown_seconds: int = 60):
        self.cooldown_seconds = cooldown_seconds
        self._last_alert_by_event: dict[str, datetime] = {}

    def should_generate(self, event_id: str, now: datetime | None = None) -> bool:
        current = now or datetime.utcnow()
        previous = self._last_alert_by_event.get(event_id)
        if previous and (current - previous) < timedelta(seconds=self.cooldown_seconds):
            return False
        self._last_alert_by_event[event_id] = current
        return True

    def create_alert(self, event_id: str, severity: str, title: str, message: str, source: str, metadata: dict | None = None, now: datetime | None = None) -> AlertCreate:
        timestamp = now or datetime.utcnow()
        return AlertCreate(
            event_id=event_id,
            severity=severity,
            title=title,
            message=message,
            timestamp=timestamp,
            source=source,
            status="generated",
            metadata=metadata or {},
        )

    def to_response(self, alert_id: str, alert: AlertCreate) -> AlertResponse:
        return AlertResponse(
            id=alert_id,
            event_id=alert.event_id,
            severity=alert.severity,
            title=alert.title,
            message=alert.message,
            timestamp=alert.timestamp,
            source=alert.source,
            status=alert.status,
            metadata=alert.metadata,
        )
