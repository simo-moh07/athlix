from datetime import date

from pydantic import BaseModel, Field


class WorkoutLogCreate(BaseModel):
    workout_name: str = Field(min_length=1, max_length=150)
    workout_date: date
    duration_minutes: int = Field(ge=1, le=1440)
    notes: str | None = None


class WorkoutLogUpdate(BaseModel):
    workout_name: str = Field(min_length=1, max_length=150)
    workout_date: date
    duration_minutes: int = Field(ge=1, le=1440)
    notes: str | None = None
