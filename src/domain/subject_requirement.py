from pydantic import BaseModel, Field


class SubjectRequirement(BaseModel):
    section_id: str = Field(min_length=1)
    subject_id: str = Field(min_length=1)

    sessions_per_week: int = Field(gt=0)
    session_duration: int = Field(gt=0)