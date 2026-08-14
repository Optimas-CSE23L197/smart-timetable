import pytest
from pydantic import ValidationError

from src.domain.section import Section


def test_valid_section():
    section = Section(
        id="10A",
        class_name="10",
        name="A",
        student_count=42,
    )

    assert section.id == "10A"
    assert section.student_count == 42


def test_student_count_must_be_positive():
    with pytest.raises(ValidationError):
        Section(
            id="10A",
            class_name="10",
            name="A",
            student_count=0,
        )


def test_section_requires_name():
    with pytest.raises(ValidationError):
        Section(
            id="10A",
            class_name="10",
            name="",
            student_count=42,
        )