import pytest
from pydantic import ValidationError

from src.domain.timetable_assignment import TimetableAssignment


def test_valid_assignment():
    assignment = TimetableAssignment(
        section_id="10A",
        subject_id="MATH",
        teacher_id="T001",
        room_id="R101",
        day="MON",
        period_id="P3",
        duration=1,
    )

    assert assignment.section_id == "10A"
    assert assignment.subject_id == "MATH"
    assert assignment.teacher_id == "T001"
    assert assignment.room_id == "R101"


def test_multi_period_assignment():
    assignment = TimetableAssignment(
        section_id="10A",
        subject_id="PHY-LAB",
        teacher_id="T002",
        room_id="LAB01",
        day="MON",
        period_id="P3",
        duration=2,
    )

    assert assignment.duration == 2


def test_duration_must_be_positive():
    with pytest.raises(ValidationError):
        TimetableAssignment(
            section_id="10A",
            subject_id="MATH",
            teacher_id="T001",
            room_id="R101",
            day="MON",
            period_id="P3",
            duration=0,
        )


def test_section_id_is_required():
    with pytest.raises(ValidationError):
        TimetableAssignment(
            section_id="",
            subject_id="MATH",
            teacher_id="T001",
            room_id="R101",
            day="MON",
            period_id="P3",
            duration=1,
        )