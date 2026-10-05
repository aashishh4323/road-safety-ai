from pydantic import BaseModel

from app.schemas.alert import AlertResponse
from app.schemas.event import EventResponse


class DashboardSummary(BaseModel):
    total_events: int
    active_alerts: int
    critical_incidents: int
    potholes_detected: int
    helmet_violations: int
    seatbelt_violations: int
    vehicles_detected: int


class RecentEventsResponse(BaseModel):
    items: list[EventResponse]


class ActiveAlertsResponse(BaseModel):
    items: list[AlertResponse]
