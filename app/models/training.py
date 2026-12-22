from pydantic import BaseModel, Field


class ExerciseCreate(BaseModel):
    exercise_name: str = Field(min_length=1, max_length=150)
    sets: int = Field(ge=1, le=20)
    repetitions: str = Field(min_length=1, max_length=50)
    rest_seconds: int = Field(ge=0, le=600)
    exercise_order: int = Field(ge=1)
    notes: str | None = None


class TrainingDayCreate(BaseModel):
    day_number: int = Field(ge=1, le=7)
    title: str = Field(min_length=1, max_length=150)
    description: str | None = None
    exercises: list[ExerciseCreate] = Field(default_factory=list)


class TrainingProgramCreate(BaseModel):
    title: str = Field(min_length=1, max_length=150)
    description: str | None = None
    duration_weeks: int = Field(ge=1, le=52)
    days: list[TrainingDayCreate] = Field(min_length=1, max_length=7)
