from pydantic import BaseModel, Field


class TeacherWorkload(BaseModel):
    teacher_id: str = Field(min_length=1)

    max_sessions_per_day: int = Field(gt=0)
    max_sessions_per_week: int = Field(gt=0)

    max_consecutive_sessions: int = Field(gt=0)