from datetime import datetime

from pydantic import BaseModel


class LogoutResponse(BaseModel):

    message: str
    username: str
    blacklisted_at: datetime

    class Config:
        from_attributes = True