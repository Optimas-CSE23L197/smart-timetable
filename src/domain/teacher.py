from pydantic import BaseModel, Field

from src.domain.qualification import Qualification


class Teacher(BaseModel):
    id: str = Field(min_length=1)
    name: str = Field(min_length=1)
    qualifications: list[Qualification] = Field(default_factory=list)