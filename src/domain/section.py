from pydantic import BaseModel, Field


class Section(BaseModel):
    id: str = Field(min_length=1)
    class_name: str = Field(min_length=1)
    name: str = Field(min_length=1)
    student_count: int = Field(gt=0)