from pydantic import BaseModel, Field

from src.domain.time import TimeStructure


class School(BaseModel):
    id: str = Field(min_length=1)
    name: str = Field(min_length=1)
    time_structure: TimeStructure