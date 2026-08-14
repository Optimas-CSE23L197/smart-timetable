import pytest
from pydantic import ValidationError

from src.domain.restriction import TeacherRestriction


def test_teacher_floor_restriction():
    restriction = TeacherRestriction(
        teacher_id="T001",
        max_floor=0,
    )

    assert restriction.teacher_id == "T001"
    assert restriction.max_floor == 0


def test_preferred_floor():
    restriction = TeacherRestriction(
        teacher_id="T002",
        preferred_floor=0,
    )

    assert restriction.preferred_floor == 0


def test_accessible_room_requirement():
    restriction = TeacherRestriction(
        teacher_id="T003",
        requires_accessible_room=True,
    )

    assert restriction.requires_accessible_room is True


def test_room_distance_limit():
    restriction = TeacherRestriction(
        teacher_id="T004",
        max_room_distance=100.0,
    )

    assert restriction.max_room_distance == 100.0


def test_ground_duty_can_be_restricted():
    restriction = TeacherRestriction(
        teacher_id="T005",
        ground_duty_allowed=False,
    )

    assert restriction.ground_duty_allowed is False


def test_teacher_id_is_required():
    with pytest.raises(ValidationError):
        TeacherRestriction(
            teacher_id="",
        )


def test_room_distance_must_be_positive():
    with pytest.raises(ValidationError):
        TeacherRestriction(
            teacher_id="T001",
            max_room_distance=0,
        )