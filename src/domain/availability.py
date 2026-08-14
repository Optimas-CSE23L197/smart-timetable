from pydantic import BaseModel, Field, field_validator


class TeacherAvailability(BaseModel):
    teacher_id: str = Field(min_length=1)
    day: str = Field(min_length=1)
    period_ids: list[str] = Field(min_length=1)

    @field_validator("period_ids")
    @classmethod
    def validate_period_ids(cls, value: list[str]) -> list[str]:
        if len(value) != len(set(value)):
            raise ValueError("period_ids must be unique")

        return value