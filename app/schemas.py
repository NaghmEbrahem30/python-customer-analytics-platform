from datetime import datetime

from pydantic import BaseModel, Field


class EventCreate(BaseModel):
    customer_id: str = Field(min_length=2, max_length=100)
    event_type: str = Field(min_length=2, max_length=100)
    amount: float = 0.0


class EventResponse(BaseModel):
    id: int
    customer_id: str
    event_type: str
    amount: float
    created_at: datetime

    class Config:
        from_attributes = True
