from pydantic import BaseModel, Field
from typing import List


class School(BaseModel):
    name: str
    working_days: List[str]
    periods_per_day: int = Field(gt=0)


class Section(BaseModel):
    id: str
    class_name: str
    student_count: int = Field(gt=0)


class Subject(BaseModel):
    id: str
    name: str


class Teacher(BaseModel):
    id: str
    name: str
    subjects: List[str]
    sections: List[str]


class SubjectRequirement(BaseModel):
    section: str
    subject: str
    periods_per_week: int = Field(gt=0)


class SchoolConfig(BaseModel):
    school: School
    sections: List[Section]
    subjects: List[Subject]
    teachers: List[Teacher]
    requirements: List[SubjectRequirement]