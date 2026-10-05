import json

from fastapi import APIRouter, Depends, HTTPException, Query

from app.api.dependencies import get_repository
from app.database.repository import Repository
from app.schemas.alert import AlertCreate, AlertResponse

router = APIRouter(prefix="/api/alerts", tags=["alerts"])


def _to_response(record) -> AlertResponse:
    return AlertResponse(
        id=record.id,
        event_id=record.event_id,
        severity=record.severity,
        title=record.title,
        message=record.message,
        timestamp=record.timestamp,
        source=record.source,
        status=record.status,
        metadata=json.loads(record.metadata_json),
    )


@router.get("", response_model=list[AlertResponse])
def list_alerts(skip: int = Query(default=0, ge=0), limit: int = Query(default=50, ge=1, le=200), status: str | None = None, repository: Repository = Depends(get_repository)):
    return [_to_response(record) for record in repository.list_alerts(skip=skip, limit=limit, status=status)]


@router.get("/{alert_id}", response_model=AlertResponse)
def get_alert(alert_id: str, repository: Repository = Depends(get_repository)):
    record = repository.get_alert(alert_id)
    if not record:
        raise HTTPException(status_code=404, detail="Alert not found")
    return _to_response(record)


@router.post("", response_model=AlertResponse, status_code=201)
def create_alert(payload: AlertCreate, repository: Repository = Depends(get_repository)):
    record = repository.create_alert(payload)
    return _to_response(record)


@router.post("/{alert_id}/acknowledge", response_model=AlertResponse)
def acknowledge_alert(alert_id: str, repository: Repository = Depends(get_repository)):
    record = repository.update_alert_status(alert_id, "acknowledged")
    if not record:
        raise HTTPException(status_code=404, detail="Alert not found")
    return _to_response(record)


@router.post("/{alert_id}/resolve", response_model=AlertResponse)
def resolve_alert(alert_id: str, repository: Repository = Depends(get_repository)):
    record = repository.update_alert_status(alert_id, "resolved")
    if not record:
        raise HTTPException(status_code=404, detail="Alert not found")
    return _to_response(record)
