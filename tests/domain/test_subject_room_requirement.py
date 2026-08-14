import pytest
from pydantic import ValidationError

from src.domain.subject_room_requirement import SubjectRoomRequirement


def test_subject_room_requirement():
    requirement = SubjectRoomRequirement(
        subject_id="PHY-LAB",
        capability="PHYSICS_LAB",
    )

    assert requirement.subject_id == "PHY-LAB"
    assert requirement.capability == "PHYSICS_LAB"
    assert requirement.required is True


def test_optional_room_requirement():
    requirement = SubjectRoomRequirement(
        subject_id="MATH",
        capability="PROJECTOR",
        required=False,
    )

    assert requirement.required is False


def test_subject_id_is_required():
    with pytest.raises(ValidationError):
        SubjectRoomRequirement(
            subject_id="",
            capability="PHYSICS_LAB",
        )


def test_capability_is_required():
    with pytest.raises(ValidationError):
        SubjectRoomRequirement(
            subject_id="PHY-LAB",
            capability="",
        )