from enum import Enum

from pydantic import BaseModel, Field


class RoomType(str, Enum):
    CLASSROOM = "CLASSROOM"
    LAB = "LAB"


class Room(BaseModel):
    id: str = Field(min_length=1)
    name: str = Field(min_length=1)
    type: RoomType = RoomType.CLASSROOM
    capacity: int = Field(gt=0)
    floor: int