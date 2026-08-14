import pytest
from pydantic import ValidationError

from src.domain.room import Room, RoomType


def test_default_room_is_classroom():
    room = Room(
        id="R101",
        name="Room 101",
        capacity=45,
        floor=1,
    )

    assert room.type == RoomType.CLASSROOM


def test_lab_room():
    room = Room(
        id="LAB01",
        name="Physics Lab",
        type=RoomType.LAB,
        capacity=40,
        floor=1,
    )

    assert room.type == RoomType.LAB
    assert room.capacity == 40


def test_room_capacity_must_be_positive():
    with pytest.raises(ValidationError):
        Room(
            id="R101",
            name="Room 101",
            capacity=0,
            floor=1,
        )


def test_room_requires_name():
    with pytest.raises(ValidationError):
        Room(
            id="R101",
            name="",
            capacity=45,
            floor=1,
        )


def test_room_requires_id():
    with pytest.raises(ValidationError):
        Room(
            id="",
            name="Room 101",
            capacity=45,
            floor=1,
        )


def test_room_floor_can_be_zero():
    room = Room(
        id="R001",
        name="Ground Floor Room",
        capacity=30,
        floor=0,
    )

    assert room.floor == 0