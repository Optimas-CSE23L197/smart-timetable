from pydantic import BaseModel, Field


class Qualification(BaseModel):
    subject_id: str = Field(min_length=1)