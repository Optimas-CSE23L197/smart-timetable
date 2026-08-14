import pytest
from pydantic import ValidationError

from src.domain.workload import TeacherWorkload


def test_valid_teacher_workload():
    workload = TeacherWorkload(
        teacher_id="T001",
        max_sessions_per_day=6,
        max_sessions_per_week=28,
        max_consecutive_sessions=3,
    )

    assert workload.teacher_id == "T001"
    assert workload.max_sessions_per_day == 6
    assert workload.max_sessions_per_week == 28
    assert workload.max_consecutive_sessions == 3


def test_restricted_teacher_workload():
    workload = TeacherWorkload(
        teacher_id="T002",
        max_sessions_per_day=4,
        max_sessions_per_week=20,
        max_consecutive_sessions=2,
    )

    assert workload.max_sessions_per_day == 4
    assert workload.max_sessions_per_week == 20
    assert workload.max_consecutive_sessions == 2


def test_daily_limit_must_be_positive():
    with pytest.raises(ValidationError):
        TeacherWorkload(
            teacher_id="T001",
            max_sessions_per_day=0,
            max_sessions_per_week=28,
            max_consecutive_sessions=3,
        )


def test_weekly_limit_must_be_positive():
    with pytest.raises(ValidationError):
        TeacherWorkload(
            teacher_id="T001",
            max_sessions_per_day=6,
            max_sessions_per_week=0,
            max_consecutive_sessions=3,
        )


def test_consecutive_limit_must_be_positive():
    with pytest.raises(ValidationError):
        TeacherWorkload(
            teacher_id="T001",
            max_sessions_per_day=6,
            max_sessions_per_week=28,
            max_consecutive_sessions=0,
        )


def test_teacher_id_is_required():
    with pytest.raises(ValidationError):
        TeacherWorkload(
            teacher_id="",
            max_sessions_per_day=6,
            max_sessions_per_week=28,
            max_consecutive_sessions=3,
        )