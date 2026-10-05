from fastapi import Depends
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.database.repository import Repository
from app.events.service import EventService


def get_repository(db: Session = Depends(get_db)) -> Repository:
    return Repository(db)


def get_event_service(repository: Repository = Depends(get_repository)) -> EventService:
    return EventService(repository)
