from datetime import datetime

from sqlalchemy.orm import Session

from models.customer import Customer
from models.scheduled_job import ScheduledJobLog

from services.inventory_service import (
    release_expired_reservations
)
from services.webhook_service import (
    retry_failed_webhooks
)


def run_customer_status_job(
    db: Session
):

    total_customers = (
        db.query(Customer).count()
    )

    active_customers = (
        db.query(Customer)
        .filter(
            Customer.status == "ACTIVE"
        )
        .count()
    )

    job_log = ScheduledJobLog(
        job_name="Customer Status Report",
        message="Customer status report generated successfully",
        customer_count=total_customers,
        active_count=active_customers,
        executed_at=datetime.utcnow()
    )

    db.add(job_log)

    db.commit()

    db.refresh(job_log)

    return job_log


def run_inventory_reservation_job(
    db: Session
):

    released_count = (
        release_expired_reservations(db)
    )

    return {
        "job_name": "Inventory Reservation Expiration",
        "message": "Expired inventory reservations released successfully",
        "released_count": released_count,
        "executed_at": datetime.utcnow()
    }


def run_webhook_retry_job(
    db: Session
):

    retried_count = (
        retry_failed_webhooks(db)
    )

    return {
        "job_name": "Webhook Retry Job",
        "message": "Failed webhooks retry completed",
        "retried_count": retried_count,
        "executed_at": datetime.utcnow()
    }