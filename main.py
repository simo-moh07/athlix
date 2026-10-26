from pathlib import Path

from fastapi.staticfiles import StaticFiles
from fastapi import FastAPI
from fastapi.responses import FileResponse
from typing import Literal
from pydantic import BaseModel, Field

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