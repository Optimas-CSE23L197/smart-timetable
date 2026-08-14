from pydantic import BaseModel, Field


class SubjectRoomRequirement(BaseModel):
    subject_id: str = Field(min_length=1)
    capability: str = Field(min_length=1)
    required: bool = True