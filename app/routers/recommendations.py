
from fastapi import APIRouter, Depends, HTTPException, status

from app.core.dependencies import get_current_user
from app.routers.profiles import get_current_athlete
from app.database.operations import get_all_profiles
from app.services.recommendation_engine import generate_recommendation


router = APIRouter(
    prefix="/api/recommendations",
    tags=["Recommendations"]
)


@router.get("/")
def get_recommendations(
    current_user: dict = Depends(get_current_athlete)
):
    profiles = get_all_profiles(current_user["id"])

    if not profiles:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Please create your athlete profile before requesting recommendations."
        )

    profile = profiles[0]

    try:
        recommendation = generate_recommendation(profile)
        return recommendation

    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(error)
        )
