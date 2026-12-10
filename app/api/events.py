from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.event import VehicleEvent
from app.schemas.event import EventCreate, EventResponse

router = APIRouter(
    prefix="/events",
    tags=["Events"]
)


@router.post("/", response_model=EventResponse)
def create_event(
    event: EventCreate,
    db: Session = Depends(get_db)
):
    record = VehicleEvent(**event.model_dump())

    db.add(record)
    db.commit()
    db.refresh(record)

    return record


@router.get("/", response_model=list[EventResponse])
def get_events(
    limit: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db)
):
    return (
        db.query(VehicleEvent)
        .order_by(VehicleEvent.id.desc())
        .limit(limit)
        .all()
    )