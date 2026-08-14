from datetime import datetime

from pydantic import BaseModel


class ScheduledJobResponse(BaseModel):

    id: int
    job_name: str
    message: str
    customer_count: int
    active_count: int
    executed_at: datetime

    class Config:
        from_attributes = True


class ScheduledJobStatusResponse(BaseModel):

    message: str
    checked_by: str
    records: list[ScheduledJobResponse]