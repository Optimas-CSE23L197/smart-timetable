import pytest
from pydantic import ValidationError

from src.domain.subject_requirement import SubjectRequirement


def test_single_period_subject_requirement():
    requirement = SubjectRequirement(
        section_id="10A",
        subject_id="MATH",
        sessions_per_week=5,
        session_duration=1,
    )

    assert requirement.section_id == "10A"
    assert requirement.subject_id == "MATH"
    assert requirement.sessions_per_week == 5
    assert requirement.session_duration == 1


def test_multi_period_practical_requirement():
    requirement = SubjectRequirement(
        section_id="10A",
        subject_id="PHY-LAB",
        sessions_per_week=2,
        session_duration=2,
    )

    assert requirement.sessions_per_week == 2
    assert requirement.session_duration == 2


def test_sessions_per_week_must_be_positive():
    with pytest.raises(ValidationError):
        SubjectRequirement(
            section_id="10A",
            subject_id="MATH",
            sessions_per_week=0,
            session_duration=1,
        )


def test_session_duration_must_be_positive():
    with pytest.raises(ValidationError):
        SubjectRequirement(
            section_id="10A",
            subject_id="MATH",
            sessions_per_week=5,
            session_duration=0,
        )


def test_section_id_is_required():
    with pytest.raises(ValidationError):
        SubjectRequirement(
            section_id="",
            subject_id="MATH",
            sessions_per_week=5,
            session_duration=1,
        )


def test_subject_id_is_required():
    with pytest.raises(ValidationError):
        SubjectRequirement(
            section_id="10A",
            subject_id="",
            sessions_per_week=5,
            session_duration=1,
        )