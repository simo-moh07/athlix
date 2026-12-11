from pathlib import Path
from fastapi.staticfiles import StaticFiles
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from typing import Literal
from pydantic import BaseModel, Field
from database import (
    get_profile,
    save_profile,
    get_all_profiles,
    update_profile,
    delete_profile
)

app = FastAPI(title="ATHLIX")
PROJECT_DIR = Path(__file__).resolve().parent
app.mount(
    "/static",
    StaticFiles(directory=PROJECT_DIR / "static"),
    name="static",
)

@app.get("/", response_class=FileResponse)
def home():
    return FileResponse(PROJECT_DIR / "index.html")

@app.get("/profile", response_class=FileResponse)
def athlete_profile_page():
    return FileResponse(PROJECT_DIR / "profile.html")

@app.get("/api/health")
def health():
    return {"message": "ATHLIX backend is running"}

@app.get("/api/sports")
def get_sports():
    return {"sports": ["Boxing", "Football", "Cycling"]}

class AthleteProfile(BaseModel):
    sport: Literal["Boxing", "Football", "Cycling"]
    level: Literal["Beginner", "Intermediate", "Advanced"]
    training_days: int = Field(ge=1, le=7)


@app.post("/api/profile/preview", response_model=AthleteProfile)
def preview_profile(profile: AthleteProfile):
    return profile

class SavedAthleteProfile(AthleteProfile):
    id: int


@app.post("/api/profiles", response_model=SavedAthleteProfile, status_code=201)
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
@app.get("/api/profiles/{profile_id}", response_model=SavedAthleteProfile)
def read_profile(profile_id: int):
    profile = get_profile(profile_id)

    if profile is None:
        raise HTTPException(status_code=404, detail="Profile not found")

    return profile
@app.get("/api/profiles", response_model=list[SavedAthleteProfile])
def read_all_profiles():
    profiles = get_all_profiles()
    return profiles
@app.put("/api/profiles/{profile_id}", response_model=SavedAthleteProfile)
def edit_profile(profile_id: int, profile: AthleteProfile):
    updated = update_profile(
        profile_id,
        profile.sport,
        profile.level,
        profile.training_days
    )

    if not updated:
        raise HTTPException(status_code=404, detail="Profile not found")

    return get_profile(profile_id)
@app.delete("/api/profiles/{profile_id}")
def remove_profile(profile_id: int):
    deleted = delete_profile(profile_id)

    if not deleted:
        raise HTTPException(status_code=404, detail="Profile not found")

    return {"message": "Profile deleted successfully"}