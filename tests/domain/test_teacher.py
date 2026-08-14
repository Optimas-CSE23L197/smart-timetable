from src.domain.qualification import Qualification
from src.domain.teacher import Teacher


def test_teacher_can_have_qualifications():
    teacher = Teacher(
        id="T001",
        name="Rahul Sharma",
        qualifications=[
            Qualification(subject_id="MATH"),
            Qualification(subject_id="PHYSICS"),
        ],
    )

    assert teacher.id == "T001"
    assert len(teacher.qualifications) == 2


def test_teacher_can_have_no_qualifications():
    teacher = Teacher(
        id="T001",
        name="Rahul Sharma",
    )

    assert teacher.qualifications == []


def test_qualification_references_subject():
    qualification = Qualification(
        subject_id="MATH",
    )

    assert qualification.subject_id == "MATH"