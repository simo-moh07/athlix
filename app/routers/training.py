from fastapi import APIRouter, Depends, HTTPException, status

from app.core.dependencies import get_current_user
from app.models.training import TrainingProgramCreate
from app.database.operations import get_athlete_profile_by_user_id
from app.database.training_operations import (
    create_training_program,
    get_training_programs_for_user,
    get_training_program_by_id,
    update_training_program,
    delete_training_program
)

router = APIRouter(
    prefix="/api/training",
    tags=["Training Programs"]
)

@router.post("/", status_code=status.HTTP_201_CREATED)
def create_program(
    program: TrainingProgramCreate,
    current_user: dict = Depends(get_current_user)
):
    athlete_profile = get_athlete_profile_by_user_id(current_user["id"])

    if not athlete_profile:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Athlete profile not found. Please create your profile first."
        )

    program_id = create_training_program(
        athlete_profile_id=athlete_profile["id"],
        created_by_user_id=current_user["id"],
        program=program
    )

    return {
        "message": "Training program created successfully.",
        "program_id": program_id
    }

@router.get("/")
def get_my_training_programs(
    current_user: dict = Depends(get_current_user)
):
    programs = get_training_programs_for_user(current_user["id"])

    return {
        "programs": programs
    }

@router.get("/{program_id}")
def get_training_program(
    program_id: int,
    current_user: dict = Depends(get_current_user)
):
    program = get_training_program_by_id(
        user_id=current_user["id"],
        program_id=program_id
    )

    if not program:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Training program not found."
        )

    return program

@router.put("/{program_id}")
def update_program(
    program_id: int,
    program: TrainingProgramCreate,
    current_user: dict = Depends(get_current_user)
):
    updated = update_training_program(
        user_id=current_user["id"],
        program_id=program_id,
        program=program
    )

    if not updated:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Training program not found."
        )

    return {
        "message": "Training program updated successfully.",
        "program_id": program_id
    }

@router.delete("/{program_id}")
def delete_program(
    program_id: int,
    current_user: dict = Depends(get_current_user)
):
    deleted = delete_training_program(
        user_id=current_user["id"],
        program_id=program_id
    )

    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Training program not found."
        )

    return {
        "message": "Training program deleted successfully.",
        "program_id": program_id
    }