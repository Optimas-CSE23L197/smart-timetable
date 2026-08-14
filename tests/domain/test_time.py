import pytest
from pydantic import ValidationError

from src.domain.time import Period, PeriodType, TimeStructure


def test_valid_period():
    period = Period(
        id="P1",
        name="Period 1",
        start_time="08:00",
        end_time="08:45",
    )

    assert period.type == PeriodType.TEACHING


def test_period_end_must_be_after_start():
    with pytest.raises(ValidationError):
        Period(
            id="P1",
            name="Period 1",
            start_time="09:00",
            end_time="08:45",
        )


def test_period_ids_must_be_unique():
    with pytest.raises(ValidationError):
        TimeStructure(
            working_days=["MON", "TUE"],
            periods=[
                Period(
                    id="P1",
                    name="Period 1",
                    start_time="08:00",
                    end_time="08:45",
                ),
                Period(
                    id="P1",
                    name="Period 2",
                    start_time="08:45",
                    end_time="09:30",
                ),
            ],
        )


def test_overlapping_periods_are_rejected():
    with pytest.raises(ValidationError):
        TimeStructure(
            working_days=["MON"],
            periods=[
                Period(
                    id="P1",
                    name="Period 1",
                    start_time="08:00",
                    end_time="08:45",
                ),
                Period(
                    id="P2",
                    name="Period 2",
                    start_time="08:30",
                    end_time="09:15",
                ),
            ],
        )