from pydantic import BaseModel, Field, field_validator


class RoomCapability(BaseModel):
    room_id: str = Field(min_length=1)
    capabilities: list[str] = Field(min_length=1)

    @field_validator("capabilities")
    @classmethod
    def validate_capabilities(cls, value: list[str]) -> list[str]:
        if len(value) != len(set(value)):
            raise ValueError("capabilities must be unique")

        return value