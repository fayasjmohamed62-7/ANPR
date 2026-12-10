from app.database import SessionLocal
from app.models.event import VehicleEvent
from app.schemas.event import EventCreate


class StorageEngine:

    def save_event(self, identifier, confidence):

        data = EventCreate(
            plate_number=identifier,
            confidence=confidence,
            event_type="entry"
        )

        with SessionLocal() as db:

            try:
                event = VehicleEvent(**data.model_dump())

                db.add(event)
                db.commit()
                db.refresh(event)

                return event.id

            except Exception:
                db.rollback()
                raise