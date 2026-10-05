from fastapi import APIRouter, Depends, Query

from app.api.dependencies import get_event_service, get_repository
from app.database.repository import Repository
from app.events.service import EventService
from app.schemas.dashboard import ActiveAlertsResponse, DashboardSummary, RecentEventsResponse

router = APIRouter(prefix="/api/dashboard", tags=["dashboard"])


@router.get("/summary", response_model=DashboardSummary)
def dashboard_summary(repository: Repository = Depends(get_repository)):
    events = repository.list_events(skip=0, limit=1000)
    alerts = repository.list_alerts(skip=0, limit=1000)
    return DashboardSummary(
        total_events=len(events),
        active_alerts=len([a for a in alerts if a.status in {"generated", "acknowledged"}]),
        critical_incidents=len([e for e in events if e.severity.lower() == "critical"]),
        potholes_detected=len([e for e in events if e.event_type == "POTHOLE"]),
        helmet_violations=len([e for e in events if e.event_type == "HELMET_VIOLATION"]),
        seatbelt_violations=len([e for e in events if e.event_type == "SEATBELT_VIOLATION"]),
        vehicles_detected=len([e for e in events if e.event_type == "VEHICLE_DETECTED"]),
    )


@router.get("/recent-events", response_model=RecentEventsResponse)
def recent_events(limit: int = Query(default=10, ge=1, le=100), service: EventService = Depends(get_event_service)):
    return RecentEventsResponse(items=service.list_events(skip=0, limit=limit))


@router.get("/active-alerts", response_model=ActiveAlertsResponse)
def active_alerts(repository: Repository = Depends(get_repository)):
    records = repository.list_alerts(skip=0, limit=200)
    active = [record for record in records if record.status in {"generated", "acknowledged"}]

    from app.api.routes.alerts import _to_response

    return ActiveAlertsResponse(items=[_to_response(record) for record in active])
