
from typing import Literal

from pydantic import BaseModel, Field


class AthleteProfile(BaseModel):
    sport: Literal["Boxing", "Football", "Cycling"]

    level: Literal["Beginner", "Intermediate", "Advanced"]

    training_days: int = Field(ge=1, le=7)


class SavedAthleteProfile(AthleteProfile):
    id: int
