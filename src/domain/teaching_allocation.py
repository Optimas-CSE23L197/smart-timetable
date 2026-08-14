from pydantic import BaseModel, Field


class TeachingAllocation(BaseModel):
    teacher_id: str = Field(min_length=1)
    section_id: str = Field(min_length=1)
    subject_id: str = Field(min_length=1)