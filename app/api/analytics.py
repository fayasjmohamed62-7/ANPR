from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func

from app.database import get_db
from app.models.event import VehicleEvent


router = APIRouter(
    prefix="/analytics",
    tags=["Analytics"]
)


@router.get("/summary")
def summary(db: Session = Depends(get_db)):

    total = db.query(VehicleEvent).count()

    unique = db.query(
        func.count(
            func.distinct(VehicleEvent.plate_number)
        )
    ).scalar()

    confidence = db.query(
        func.avg(VehicleEvent.confidence)
    ).scalar()

    return {
        "total_events": total,
        "unique_identifiers": unique,
        "average_confidence": round(
            float(confidence or 0), 4
        )
    }