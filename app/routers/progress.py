from fastapi import APIRouter, Depends, status

from app.core.dependencies import get_current_user
from app.models.progress import WorkoutLogCreate
from app.database.progress_operations import (
    create_workout_log,
    get_workout_logs
)

router = APIRouter(
    prefix="/api/progress",
    tags=["Progress Tracking"]
)


@router.post("/", status_code=status.HTTP_201_CREATED)
def add_workout_log(
    workout: WorkoutLogCreate,
    current_user: dict = Depends(get_current_user)
):
    log_id = create_workout_log(current_user["id"], workout)

    return {
        "message": "Workout logged successfully.",
        "log_id": log_id
    }


@router.get("/")
def list_workout_logs(
    current_user: dict = Depends(get_current_user)
):
    logs = get_workout_logs(current_user["id"])

    return {
        "total_workouts": len(logs),
        "logs": logs
    }