from datetime import datetime

from pydantic import BaseModel


class CustomerVersionResponse(BaseModel):

    id: int
    customer_id: int
    version: int
    name: str
    email: str
    status: str
    updated_by: str
    created_at: datetime

    class Config:
        from_attributes = True