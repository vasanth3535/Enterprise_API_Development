from datetime import datetime

from pydantic import BaseModel


# ==================================================
# WEBHOOK REQUEST
# ==================================================

class WebhookRequest(BaseModel):

    event_id: str
    event_type: str
    payload: dict


# ==================================================
# RETRY REQUEST
# ==================================================

class WebhookRetryRequest(BaseModel):

    force_fail: bool = False


# ==================================================
# WEBHOOK RESPONSE
# ==================================================

class WebhookResponse(BaseModel):

    id: int
    event_id: str
    event_type: str
    payload: dict
    status: str
    retry_count: int
    last_error: str | None
    received_at: datetime
    last_retry_at: datetime | None