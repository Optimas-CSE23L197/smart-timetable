from pydantic import BaseModel, Field


class TimetableAssignment(BaseModel):
    section_id: str = Field(min_length=1)
    subject_id: str = Field(min_length=1)
    teacher_id: str = Field(min_length=1)
    room_id: str = Field(min_length=1)

    day: str = Field(min_length=1)
    period_id: str = Field(min_length=1)

    duration: int = Field(gt=0)