import json

from fastapi import (
    APIRouter,
    BackgroundTasks,
    Depends,
    HTTPException
)

from sqlalchemy.orm import Session

from database.database import get_db

from dependencies.auth import get_current_user

from models.user import User

from schemas.background_task import (
    BackgroundTaskRequest,
    BackgroundTaskResponse
)

from services.background_task_service import (
    create_background_task,
    process_customer_report,
    get_background_task,
    get_background_tasks
)

router = APIRouter(
    prefix="/background",
    tags=["Queue-Based Processing"]
)


@router.post(
    "/tasks",
    status_code=202
)
def create_background_task_api(
    task_data: BackgroundTaskRequest,
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    if not task_data.task_name.strip():

        raise HTTPException(
            status_code=400,
            detail="Task name cannot be empty"
        )

    if not task_data.task_data.strip():

        raise HTTPException(
            status_code=400,
            detail="Task data cannot be empty"
        )

    task = create_background_task(
        db,
        task_data.task_name,
        task_data.task_data,
        current_user.username
    )

    background_tasks.add_task(
        process_customer_report,
        task.id
    )

    return {
        "message": "Task added to background processing",
        "task_id": task.id,
        "task_name": task.task_name,
        "status": task.status
    }


@router.get(
    "/tasks/{task_id}"
)
def get_background_task_api(
    task_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    task = get_background_task(
        db,
        task_id
    )

    if task is None:

        raise HTTPException(
            status_code=404,
            detail="Background task not found"
        )

    response = {
        "id": task.id,
        "task_name": task.task_name,
        "task_data": task.task_data,
        "status": task.status,
        "result": None,
        "error_message": task.error_message,
        "created_at": task.created_at,
        "started_at": task.started_at,
        "completed_at": task.completed_at,
        "created_by": task.created_by
    }

    if task.result is not None:

        try:

            response["result"] = json.loads(
                task.result
            )

        except Exception:

            response["result"] = task.result

    return response


@router.get(
    "/tasks"
)
def get_background_tasks_api(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    tasks = get_background_tasks(
        db
    )

    result = []

    for task in tasks:

        task_result = None

        if task.result is not None:

            try:

                task_result = json.loads(
                    task.result
                )

            except Exception:

                task_result = task.result

        result.append(
            {
                "id": task.id,
                "task_name": task.task_name,
                "task_data": task.task_data,
                "status": task.status,
                "result": task_result,
                "error_message": task.error_message,
                "created_at": task.created_at,
                "started_at": task.started_at,
                "completed_at": task.completed_at,
                "created_by": task.created_by
            }
        )

    return {
        "message": "Background tasks fetched successfully",
        "count": len(result),
        "data": result
    }