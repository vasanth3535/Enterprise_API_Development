from datetime import datetime

from pydantic import BaseModel


# ==================================================
# CREATE TASK REQUEST
# ==================================================

class BackgroundTaskRequest(BaseModel):

    task_name: str
    task_data: str


# ==================================================
# TASK RESPONSE
# ==================================================

class BackgroundTaskResponse(BaseModel):

    id: int
    task_name: str
    task_data: str
    status: str
    result: str | None
    error_message: str | None
    created_at: datetime
    started_at: datetime | None
    completed_at: datetime | None
    created_by: str

    class Config:

        from_attributes = True