import json

from datetime import datetime

from sqlalchemy.orm import Session

from models.webhook import WebhookEvent



def get_webhook_by_event_id(
    db: Session,
    event_id: str
):

    return (
        db.query(WebhookEvent)
        .filter(
            WebhookEvent.event_id == event_id
        )
        .first()
    )



def process_webhook(
    db: Session,
    event_id: str,
    event_type: str,
    payload: dict
):

    existing_event = get_webhook_by_event_id(
        db,
        event_id
    )

    if existing_event is not None:

        return existing_event, False

    webhook_event = WebhookEvent(
        event_id=event_id,
        event_type=event_type,
        payload=json.dumps(payload),
        status="RECEIVED",
        retry_count=0
    )

    db.add(webhook_event)

    db.commit()

    db.refresh(webhook_event)

    try:

        if payload.get("force_fail") is True:

            raise Exception(
                "Webhook processing failed"
            )

        webhook_event.status = "PROCESSED"

        webhook_event.last_error = None

    except Exception as error:

        webhook_event.status = "FAILED"

        webhook_event.retry_count += 1

        webhook_event.last_error = str(error)

        webhook_event.last_retry_at = (
            datetime.utcnow()
        )

    db.commit()

    db.refresh(webhook_event)

    return webhook_event, True



def get_webhooks(
    db: Session
):

    return (
        db.query(WebhookEvent)
        .order_by(
            WebhookEvent.id.desc()
        )
        .all()
    )



def get_webhook(
    db: Session,
    event_id: str
):

    return (
        db.query(WebhookEvent)
        .filter(
            WebhookEvent.event_id == event_id
        )
        .first()
    )



def retry_webhook(
    db: Session,
    webhook_event: WebhookEvent,
    force_fail: bool
):

    try:

        if force_fail is True:

            raise Exception(
                "Webhook processing failed"
            )

        webhook_event.status = "PROCESSED"

        webhook_event.last_error = None

        webhook_event.last_retry_at = (
            datetime.utcnow()
        )

    except Exception as error:

        webhook_event.status = "FAILED"

        webhook_event.retry_count += 1

        webhook_event.last_error = str(error)

        webhook_event.last_retry_at = (
            datetime.utcnow()
        )

    db.commit()

    db.refresh(webhook_event)

    return webhook_event


def retry_failed_webhooks(
    db: Session
):

    failed_events = (
        db.query(WebhookEvent)
        .filter(
            WebhookEvent.status == "FAILED"
        )
        .all()
    )

    retried_count = 0

    for webhook_event in failed_events:

        retry_webhook(
            db,
            webhook_event,
            False
        )

        retried_count += 1

    return retried_count