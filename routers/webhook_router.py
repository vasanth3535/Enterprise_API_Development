import json

from fastapi import (
    APIRouter,
    Depends,
    HTTPException
)

from sqlalchemy.orm import Session

from database.database import get_db

from dependencies.auth import get_current_user

from models.user import User

from schemas.webhook import (
    WebhookRequest,
    WebhookRetryRequest,
    WebhookResponse
)

from services.webhook_service import (
    process_webhook,
    get_webhooks,
    get_webhook,
    retry_webhook
)


router = APIRouter(
    prefix="/webhooks",
    tags=["Webhook Receiver"]
)



@router.post(
    "",
    response_model=WebhookResponse,
    status_code=201
)
def receive_webhook(
    webhook_data: WebhookRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    if not webhook_data.event_id.strip():

        raise HTTPException(
            status_code=400,
            detail="Event ID cannot be empty"
        )

    if not webhook_data.event_type.strip():

        raise HTTPException(
            status_code=400,
            detail="Event type cannot be empty"
        )

    webhook_event, is_new = process_webhook(
        db,
        webhook_data.event_id,
        webhook_data.event_type,
        webhook_data.payload
    )

    return {
        "id": webhook_event.id,
        "event_id": webhook_event.event_id,
        "event_type": webhook_event.event_type,
        "payload": json.loads(
            webhook_event.payload
        ),
        "status": webhook_event.status,
        "retry_count": webhook_event.retry_count,
        "last_error": webhook_event.last_error,
        "received_at": webhook_event.received_at,
        "last_retry_at": webhook_event.last_retry_at
    }




@router.get(
    "",
    response_model=list[WebhookResponse]
)
def get_all_webhooks(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    webhook_events = get_webhooks(db)

    return [
        {
            "id": event.id,
            "event_id": event.event_id,
            "event_type": event.event_type,
            "payload": json.loads(
                event.payload
            ),
            "status": event.status,
            "retry_count": event.retry_count,
            "last_error": event.last_error,
            "received_at": event.received_at,
            "last_retry_at": event.last_retry_at
        }
        for event in webhook_events
    ]



@router.get(
    "/{event_id}",
    response_model=WebhookResponse
)
def get_one_webhook(
    event_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    webhook_event = get_webhook(
        db,
        event_id
    )

    if webhook_event is None:

        raise HTTPException(
            status_code=404,
            detail="Webhook event not found"
        )

    return {
        "id": webhook_event.id,
        "event_id": webhook_event.event_id,
        "event_type": webhook_event.event_type,
        "payload": json.loads(
            webhook_event.payload
        ),
        "status": webhook_event.status,
        "retry_count": webhook_event.retry_count,
        "last_error": webhook_event.last_error,
        "received_at": webhook_event.received_at,
        "last_retry_at": webhook_event.last_retry_at
    }




@router.post(
    "/{event_id}/retry",
    response_model=WebhookResponse
)
def manual_retry_webhook(
    event_id: str,
    retry_data: WebhookRetryRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    webhook_event = get_webhook(
        db,
        event_id
    )

    if webhook_event is None:

        raise HTTPException(
            status_code=404,
            detail="Webhook event not found"
        )

    if webhook_event.status != "FAILED":

        raise HTTPException(
            status_code=400,
            detail="Only failed webhooks can be retried"
        )

    webhook_event = retry_webhook(
        db,
        webhook_event,
        retry_data.force_fail
    )

    return {
        "id": webhook_event.id,
        "event_id": webhook_event.event_id,
        "event_type": webhook_event.event_type,
        "payload": json.loads(
            webhook_event.payload
        ),
        "status": webhook_event.status,
        "retry_count": webhook_event.retry_count,
        "last_error": webhook_event.last_error,
        "received_at": webhook_event.received_at,
        "last_retry_at": webhook_event.last_retry_at
    }