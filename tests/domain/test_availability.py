import pytest
from pydantic import ValidationError

from src.domain.availability import TeacherAvailability


def test_teacher_availability():
    availability = TeacherAvailability(
        teacher_id="T001",
        day="MON",
        period_ids=["P1", "P2", "P3"],
    )

    assert availability.teacher_id == "T001"
    assert availability.day == "MON"
    assert availability.period_ids == ["P1", "P2", "P3"]


def test_part_time_teacher_availability():
    availability = TeacherAvailability(
        teacher_id="T002",
        day="WED",
        period_ids=["P4", "P5"],
    )

    assert availability.day == "WED"
    assert len(availability.period_ids) == 2


def test_period_ids_must_be_unique():
    with pytest.raises(ValidationError):
        TeacherAvailability(
            teacher_id="T001",
            day="MON",
            period_ids=["P1", "P1"],
        )


def test_teacher_id_is_required():
    with pytest.raises(ValidationError):
        TeacherAvailability(
            teacher_id="",
            day="MON",
            period_ids=["P1"],
        )


def test_day_is_required():
    with pytest.raises(ValidationError):
        TeacherAvailability(
            teacher_id="T001",
            day="",
            period_ids=["P1"],
        )


def test_period_ids_cannot_be_empty():
    with pytest.raises(ValidationError):
        TeacherAvailability(
            teacher_id="T001",
            day="MON",
            period_ids=[],
        )