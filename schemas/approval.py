from datetime import datetime

from pydantic import BaseModel


class ApprovalCreate(BaseModel):

    customer_id: int
    approval_level: int


class ApprovalAction(BaseModel):

    comments: str | None = None


class ApprovalResponse(BaseModel):

    id: int
    customer_id: int
    requested_by: str
    approval_level: int
    status: str
    approved_by: str | None
    comments: str | None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True