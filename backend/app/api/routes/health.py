from fastapi import APIRouter, Depends
from sqlalchemy import text
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.database.database import get_db

router = APIRouter(prefix="/api", tags=["health"])


@router.get("/health")
def health(db: Session = Depends(get_db)) -> dict:
    settings = get_settings()
    db_status = "ok"
    try:
        db.execute(text("SELECT 1"))
    except Exception:  # noqa: BLE001
        db_status = "error"
    return {
        "status": "ok",
        "database": db_status,
        "mock_mode": settings.mock_mode,
        "model_availability": {
            "vehicle": bool(settings.vehicle_model_path),
            "pothole": bool(settings.pothole_model_path),
            "helmet": bool(settings.helmet_model_path),
            "seatbelt": bool(settings.seatbelt_model_path),
        },
        "version": settings.app_version,
    }
