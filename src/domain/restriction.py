from pydantic import BaseModel, Field


class TeacherRestriction(BaseModel):
    teacher_id: str = Field(min_length=1)

    max_floor: int | None = None
    preferred_floor: int | None = None

    requires_accessible_room: bool = False

    max_room_distance: float | None = Field(
        default=None,
        gt=0,
    )

    ground_duty_allowed: bool = True