from datetime import datetime

from pydantic import BaseModel


class BookingCreate(BaseModel):

    resource_name: str
    booking_time: datetime


class BookingResponse(BaseModel):

    id: int
    resource_name: str
    booked_by: str
    booking_time: datetime
    status: str
    created_at: datetime

    class Config:
        from_attributes = True