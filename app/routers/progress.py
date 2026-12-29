from fastapi import APIRouter, Depends, HTTPException, status

from app.core.dependencies import get_current_user
from app.models.progress import WorkoutLogCreate, WorkoutLogUpdate
from app.database.progress_operations import (
    create_workout_log,
    get_workout_logs,
    update_workout_log,
    delete_workout_log,
    get_workout_statistics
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


@router.put("/{log_id}")
def edit_workout_log(
    log_id: int,
    workout: WorkoutLogUpdate,
    current_user: dict = Depends(get_current_user)
):
    updated = update_workout_log(current_user["id"], log_id, workout)

    if not updated:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Workout log not found."
        )

    return {"message": "Workout updated successfully."}


@router.delete("/{log_id}")
def remove_workout_log(
    log_id: int,
    current_user: dict = Depends(get_current_user)
):
    deleted = delete_workout_log(current_user["id"], log_id)

    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Workout log not found."
        )

    return {"message": "Workout deleted successfully."}

@router.get("/statistics")
def workout_statistics(
    current_user: dict = Depends(get_current_user)
):
    return get_workout_statistics(current_user["id"])
