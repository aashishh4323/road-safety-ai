from datetime import datetime

from app.database.repository import Repository
from app.schemas.event import EventCreate


def test_repository_create_and_get_event(db_session):
    repo = Repository(db_session)
    event = repo.create_event(
        EventCreate(
            id="evt_repo_1",
            event_type="VEHICLE_DETECTED",
            timestamp=datetime.utcnow(),
            source_id="camera_1",
            severity="low",
            confidence=0.6,
            related_track_ids=["t1"],
            description="repo test",
            metadata={"source": "mock"},
            status="open",
        )
    )
    fetched = repo.get_event(event.id)
    assert fetched is not None
    assert fetched.id == "evt_repo_1"
