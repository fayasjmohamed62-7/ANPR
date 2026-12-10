from datetime import datetime
from typing import Literal
from pydantic import BaseModel, Field, ConfigDict


class EventCreate(BaseModel):
    plate_number: str = Field(pattern=r"^TEST[0-9]{4}$")
    confidence: float = Field(ge=0, le=1)
    event_type: Literal["entry", "exit"]


class EventResponse(EventCreate):
    id: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)