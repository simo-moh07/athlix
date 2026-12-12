
from fastapi import APIRouter, HTTPException

from app.models.athlete import AthleteProfile, SavedAthleteProfile
from app.database.operations import (
    save_profile,
    get_profile,
    get_all_profiles,
    update_profile,
    delete_profile,
)


router = APIRouter(prefix="/api")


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
    status_code=201
)
def create_profile(profile: AthleteProfile):
    profile_id = save_profile(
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
def read_profile(profile_id: int):
    profile = get_profile(profile_id)

    if profile is None:
        raise HTTPException(
            status_code=404,
            detail="Profile not found"
        )

    return profile


@router.get(
    "/profiles",
    response_model=list[SavedAthleteProfile]
)
def read_all_profiles():
    return get_all_profiles()


@router.put(
    "/profiles/{profile_id}",
    response_model=SavedAthleteProfile
)
def edit_profile(profile_id: int, profile: AthleteProfile):
    updated = update_profile(
        profile_id,
        profile.sport,
        profile.level,
        profile.training_days,
    )

    if not updated:
        raise HTTPException(
            status_code=404,
            detail="Profile not found"
        )

    return get_profile(profile_id)


@router.delete("/profiles/{profile_id}")
def remove_profile(profile_id: int):
    deleted = delete_profile(profile_id)

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Profile not found"
        )

    return {"message": "Profile deleted successfully"}
