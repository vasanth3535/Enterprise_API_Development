from datetime import datetime

from pydantic import BaseModel


class SessionResponse(BaseModel):

    id: int
    username: str
    created_at: datetime
    is_active: str

    class Config:
        from_attributes = True


class SessionListResponse(BaseModel):

    message: str
    username: str
    sessions: list[SessionResponse]