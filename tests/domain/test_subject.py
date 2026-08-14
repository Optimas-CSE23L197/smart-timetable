import pytest
from pydantic import ValidationError

from src.domain.subject import Subject, SubjectType


def test_default_subject_is_theory():
    subject = Subject(
        id="MATH",
        name="Mathematics",
    )

    assert subject.type == SubjectType.THEORY


def test_practical_subject():
    subject = Subject(
        id="PHY-LAB",
        name="Physics Practical",
        type=SubjectType.PRACTICAL,
    )

    assert subject.type == SubjectType.PRACTICAL


def test_subject_requires_name():
    with pytest.raises(ValidationError):
        Subject(
            id="MATH",
            name="",
        )