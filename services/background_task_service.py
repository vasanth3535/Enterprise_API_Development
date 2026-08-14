import json

from datetime import datetime

from sqlalchemy.orm import Session

from database.database import SessionLocal

from models.background_task import BackgroundTask

from models.customer import Customer




def create_background_task(
    db: Session,
    task_name: str,
    task_data: str,
    username: str
):

    task = BackgroundTask(
        task_name=task_name,
        task_data=task_data,
        status="QUEUED",
        created_by=username,
        created_at=datetime.utcnow()
    )

    db.add(task)

    db.commit()

    db.refresh(task)

    return task

def process_customer_report(
    task_id: int
):

    db = SessionLocal()

    try:

        print("")
        print("==========================================")
        print("BACKGROUND TASK STARTED")
        print("==========================================")

        task = (
            db.query(BackgroundTask)
            .filter(
                BackgroundTask.id == task_id
            )
            .first()
        )

        if task is None:

            print(
                f"Task {task_id} not found"
            )

            return

        print(
            f"Task ID      : {task.id}"
        )

        print(
            f"Task Name    : {task.task_name}"
        )

        print(
            f"Task Data    : {task.task_data}"
        )

        print(
            f"Created By   : {task.created_by}"
        )


        task.status = "PROCESSING"

        task.started_at = datetime.utcnow()

        db.commit()

        print(
            "Status       : PROCESSING"
        )

        print(
            "Generating customer report..."
        )



        customers = (
            db.query(Customer)
            .all()
        )

        total_customers = len(
            customers
        )

        active_customers = 0

        inactive_customers = 0

        for customer in customers:

            if customer.status == "ACTIVE":

                active_customers += 1

            else:

                inactive_customers += 1

        print(
            f"Total Customers    : {total_customers}"
        )

        print(
            f"Active Customers   : {active_customers}"
        )

        print(
            f"Inactive Customers : {inactive_customers}"
        )



        report = {
            "total_customers": total_customers,
            "active_customers": active_customers,
            "inactive_customers": inactive_customers
        }



        task.result = json.dumps(
            report
        )

        task.status = "COMPLETED"

        task.completed_at = datetime.utcnow()

        db.commit()

        print(
            "Status       : COMPLETED"
        )

        print(
            "Report saved successfully"
        )

        print("")
        print("==========================================")
        print("BACKGROUND TASK FINISHED")
        print("==========================================")
        print("")

    except Exception as error:

        print("")
        print("==========================================")
        print("BACKGROUND TASK FAILED")
        print("==========================================")

        print(
            f"Task ID      : {task_id}"
        )

        print(
            f"Error        : {error}"
        )

        print("==========================================")
        print("")

        task = (
            db.query(BackgroundTask)
            .filter(
                BackgroundTask.id == task_id
            )
            .first()
        )

        if task is not None:

            task.status = "FAILED"

            task.error_message = str(
                error
            )

            task.completed_at = datetime.utcnow()

            db.commit()

    finally:

        db.close()




def get_background_task(
    db: Session,
    task_id: int
):

    return (
        db.query(BackgroundTask)
        .filter(
            BackgroundTask.id == task_id
        )
        .first()
    )


def get_background_tasks(
    db: Session
):

    return (
        db.query(BackgroundTask)
        .order_by(
            BackgroundTask.id.desc()
        )
        .all()
    )