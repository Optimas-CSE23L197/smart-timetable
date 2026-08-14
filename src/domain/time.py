from datetime import time
from enum import Enum

from pydantic import BaseModel, Field, model_validator


class PeriodType(str, Enum):
    TEACHING = "TEACHING"
    BREAK = "BREAK"
    ASSEMBLY = "ASSEMBLY"


class Period(BaseModel):
    id: str = Field(min_length=1)
    name: str = Field(min_length=1)
    start_time: time
    end_time: time
    type: PeriodType = PeriodType.TEACHING

    @model_validator(mode="after")
    def validate_time_range(self):
        if self.end_time <= self.start_time:
            raise ValueError(
                "end_time must be after start_time"
            )

        return self


class TimeStructure(BaseModel):
    working_days: list[str] = Field(min_length=1)
    periods: list[Period] = Field(min_length=1)

    @model_validator(mode="after")
    def validate_periods(self):
        period_ids = [period.id for period in self.periods]

        if len(period_ids) != len(set(period_ids)):
            raise ValueError("Period IDs must be unique")

        ordered_periods = sorted(
            self.periods,
            key=lambda period: period.start_time,
        )

        for current, next_period in zip(
            ordered_periods,
            ordered_periods[1:],
        ):
            if current.end_time > next_period.start_time:
                raise ValueError(
                    f"Periods overlap: "
                    f"{current.id} and {next_period.id}"
                )

        return self