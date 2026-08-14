from apscheduler.schedulers.background import (
    BackgroundScheduler
)

from database.database import SessionLocal


scheduler = BackgroundScheduler(
    timezone="Asia/Kolkata"
)


def scheduled_customer_job():

    from services.scheduled_job_service import (
        run_customer_status_job
    )

    db = SessionLocal()

    try:

        run_customer_status_job(db)

        print(
            "Scheduled customer job completed"
        )

    except Exception as error:

        db.rollback()

        print(
            f"Scheduled job error: {error}"
        )

    finally:

        db.close()


def start_scheduler():

    if scheduler.running:
        return

    scheduler.add_job(
        scheduled_customer_job,
        trigger="cron",
        hour=9,
        minute=0,
        id="customer_status_job",
        replace_existing=True
    )

    scheduler.start()

    print(
        "Scheduler started successfully"
    )


def stop_scheduler():

    if scheduler.running:

        scheduler.shutdown()

        print(
            "Scheduler stopped successfully"
        )