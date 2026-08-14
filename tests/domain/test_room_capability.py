import pytest
from pydantic import ValidationError

from src.domain.room_capability import RoomCapability


def test_room_capabilities():
    capability = RoomCapability(
        room_id="LAB01",
        capabilities=[
            "PHYSICS_LAB",
            "PROJECTOR",
        ],
    )

    assert capability.room_id == "LAB01"
    assert "PHYSICS_LAB" in capability.capabilities


def test_accessibility_capability():
    capability = RoomCapability(
        room_id="R101",
        capabilities=[
            "WHEELCHAIR_ACCESSIBLE",
        ],
    )

    assert "WHEELCHAIR_ACCESSIBLE" in capability.capabilities


def test_capabilities_must_be_unique():
    with pytest.raises(ValidationError):
        RoomCapability(
            room_id="R101",
            capabilities=[
                "PROJECTOR",
                "PROJECTOR",
            ],
        )


def test_room_id_is_required():
    with pytest.raises(ValidationError):
        RoomCapability(
            room_id="",
            capabilities=["PROJECTOR"],
        )


def test_capabilities_cannot_be_empty():
    with pytest.raises(ValidationError):
        RoomCapability(
            room_id="R101",
            capabilities=[],
        )