
from fastapi import APIRouter, Depends, HTTPException, status

from app.models.athlete import AthleteProfile, SavedAthleteProfile
from app.core.dependencies import get_current_user
from app.database.operations import (
    save_profile,
    get_profile,
    get_all_profiles,
    update_profile,
    delete_profile,
)


router = APIRouter(prefix="/api")


def get_current_athlete(current_user: dict = Depends(get_current_user)):
    if current_user["role"] != "athlete":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only athlete accounts can manage athlete profiles."
        )

    return current_user


@router.get("/health")
def health():
    return {"message": "ATHLIX backend is running"}


@router.get("/sports")
def get_sports():
    return {"sports": ["Boxing", "Football", "Cycling"]}


@router.post("/profile/preview", response_model=AthleteProfile)
def preview_profile(profile: AthleteProfile):
    return profile


@router.post(
    "/profiles",
    response_model=SavedAthleteProfile,
    status_code=status.HTTP_201_CREATED
)
def create_profile(
    profile: AthleteProfile,
    current_user: dict = Depends(get_current_athlete)
):
    existing_profile = get_all_profiles(current_user["id"])

    if existing_profile:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="You already have an athlete profile."
        )

    profile_id = save_profile(
        current_user["id"],
        profile.sport,
        profile.level,
        profile.training_days,
    )

    return {
        "id": profile_id,
        "sport": profile.sport,
        "level": profile.level,
        "training_days": profile.training_days,
    }


@router.get(
    "/profiles/{profile_id}",
    response_model=SavedAthleteProfile
)
def read_profile(
    profile_id: int,
    current_user: dict = Depends(get_current_athlete)
):
    profile = get_profile(profile_id, current_user["id"])

    if profile is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Profile not found"
        )

    return profile


@router.get(
    "/profiles",
    response_model=list[SavedAthleteProfile]
)
def read_all_profiles(
    current_user: dict = Depends(get_current_athlete)
):
    return get_all_profiles(current_user["id"])


@router.put(
    "/profiles/{profile_id}",
    response_model=SavedAthleteProfile
)
def edit_profile(
    profile_id: int,
    profile: AthleteProfile,
    current_user: dict = Depends(get_current_athlete)
):
    updated = update_profile(
        profile_id,
        current_user["id"],
        profile.sport,
        profile.level,
        profile.training_days,
    )

    if not updated:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Profile not found"
        )

    return get_profile(profile_id, current_user["id"])


@router.delete("/profiles/{profile_id}")
def remove_profile(
    profile_id: int,
    current_user: dict = Depends(get_current_athlete)
):
    deleted = delete_profile(profile_id, current_user["id"])

    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Profile not found"
        )

    return {"message": "Profile deleted successfully"}
