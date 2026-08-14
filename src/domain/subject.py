from enum import Enum

from pydantic import BaseModel, Field


class SubjectType(str, Enum):
    THEORY = "THEORY"
    PRACTICAL = "PRACTICAL"


class Subject(BaseModel):
    id: str = Field(min_length=1)
    name: str = Field(min_length=1)
    type: SubjectType = SubjectType.THEORY