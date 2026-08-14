from datetime import datetime

from pydantic import BaseModel


class AuditLogResponse(BaseModel):

    id: int
    username: str
    action: str
    timestamp: datetime

    class Config:
        from_attributes = True