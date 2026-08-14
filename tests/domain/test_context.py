import pytest
from pydantic import ValidationError

from src.domain.context import SchoolContext
from src.domain.school import School
from src.domain.time import Period, TimeStructure
from src.domain.subject import Subject
from src.domain.section import Section
from src.domain.teacher import Teacher
from src.domain.room import Room
from src.domain.subject_requirement import SubjectRequirement
from src.domain.teaching_allocation import TeachingAllocation
from src.domain.timetable_assignment import TimetableAssignment
from src.domain.qualification import Qualification
from src.domain.subject_room_requirement import SubjectRoomRequirement
from src.domain.room_capability import RoomCapability
from src.domain.subject_room_requirement import SubjectRoomRequirement


def create_school():
    return School(
        id="S001",
        name="Demo School",
        time_structure=TimeStructure(
            working_days=["MON", "TUE"],
            periods=[
                Period(
                    id="P1",
                    name="Period 1",
                    start_time="08:00",
                    end_time="08:45",
                ),
                Period(
                    id="P2",
                    name="Period 2",
                    start_time="08:45",
                    end_time="09:30",
                ),
            ],
        ),
    )


def test_valid_school_context():
    context = SchoolContext(
        school=create_school(),

        teachers=[
            Teacher(
                id="T001",
                name="Rahul",
                qualifications=[
                    Qualification(
                        subject_id="MATH",
                    ),
                ],
            ),
        ],

        subjects=[
            Subject(
                id="MATH",
                name="Mathematics",
            ),
        ],

        sections=[
            Section(
                id="10A",
                class_name="10",
                name="A",
                student_count=40,
            ),
        ],

        rooms=[
            Room(
                id="R101",
                name="Room 101",
                capacity=50,
                floor=1,
            ),
        ],

        requirements=[
            SubjectRequirement(
                section_id="10A",
                subject_id="MATH",
                sessions_per_week=5,
                session_duration=1,
            ),
        ],

        teaching_allocations=[
            TeachingAllocation(
                teacher_id="T001",
                section_id="10A",
                subject_id="MATH",
            ),
        ],
    )

    assert len(context.teachers) == 1
    assert len(context.subjects) == 1
    assert len(context.sections) == 1


def test_duplicate_teacher_ids_are_rejected():
    with pytest.raises(ValidationError):
        SchoolContext(
            school=create_school(),
            teachers=[
                Teacher(
                    id="T001",
                    name="Rahul",
                ),
                Teacher(
                    id="T001",
                    name="Amit",
                ),
            ],
        )


def test_unknown_section_in_requirement_is_rejected():
    with pytest.raises(ValidationError):
        SchoolContext(
            school=create_school(),
            subjects=[
                Subject(
                    id="MATH",
                    name="Mathematics",
                ),
            ],
            requirements=[
                SubjectRequirement(
                    section_id="UNKNOWN",
                    subject_id="MATH",
                    sessions_per_week=5,
                    session_duration=1,
                ),
            ],
        )


def test_unknown_subject_in_requirement_is_rejected():
    with pytest.raises(ValidationError):
        SchoolContext(
            school=create_school(),
            sections=[
                Section(
                    id="10A",
                    class_name="10",
                    name="A",
                    student_count=40,
                ),
            ],
            requirements=[
                SubjectRequirement(
                    section_id="10A",
                    subject_id="UNKNOWN",
                    sessions_per_week=5,
                    session_duration=1,
                ),
            ],
        )


def test_unknown_teacher_in_allocation_is_rejected():
    with pytest.raises(ValidationError):
        SchoolContext(
            school=create_school(),
            sections=[
                Section(
                    id="10A",
                    class_name="10",
                    name="A",
                    student_count=40,
                ),
            ],
            subjects=[
                Subject(
                    id="MATH",
                    name="Mathematics",
                ),
            ],
            teaching_allocations=[
                TeachingAllocation(
                    teacher_id="UNKNOWN",
                    section_id="10A",
                    subject_id="MATH",
                ),
            ],
        )


def test_unknown_room_in_assignment_is_rejected():
    with pytest.raises(ValidationError):
        SchoolContext(
            school=create_school(),
            teachers=[
                Teacher(
                    id="T001",
                    name="Rahul",
                ),
            ],
            subjects=[
                Subject(
                    id="MATH",
                    name="Mathematics",
                ),
            ],
            sections=[
                Section(
                    id="10A",
                    class_name="10",
                    name="A",
                    student_count=40,
                ),
            ],
            assignments=[
                TimetableAssignment(
                    section_id="10A",
                    subject_id="MATH",
                    teacher_id="T001",
                    room_id="UNKNOWN",
                    day="MON",
                    period_id="P1",
                    duration=1,
                ),
            ],
        )


def test_teacher_allocation_requires_qualification():
    context = SchoolContext(
        school=create_school(),

        teachers=[
            Teacher(
                id="T001",
                name="Rahul",
                qualifications=[
                    Qualification(
                        subject_id="MATH",
                    ),
                ],
            ),
        ],

        subjects=[
            Subject(
                id="MATH",
                name="Mathematics",
            ),
            Subject(
                id="PHYSICS",
                name="Physics",
            ),
        ],

        sections=[
            Section(
                id="10A",
                class_name="10",
                name="A",
                student_count=40,
            ),
        ],

        requirements=[
            SubjectRequirement(
                section_id="10A",
                subject_id="MATH",
                sessions_per_week=5,
                session_duration=1,
            ),
        ],

        teaching_allocations=[
            TeachingAllocation(
                teacher_id="T001",
                section_id="10A",
                subject_id="MATH",
            ),
        ],
    )

    assert context.teaching_allocations[0].subject_id == "MATH"


def test_unqualified_teacher_allocation_is_rejected():
    with pytest.raises(
        ValidationError,
        match="not qualified",
    ):
        SchoolContext(
            school=create_school(),

            teachers=[
                Teacher(
                    id="T001",
                    name="Rahul",
                    qualifications=[
                        Qualification(
                            subject_id="MATH",
                        ),
                    ],
                ),
            ],

            subjects=[
                Subject(
                    id="PHYSICS",
                    name="Physics",
                ),
            ],

            sections=[
                Section(
                    id="10A",
                    class_name="10",
                    name="A",
                    student_count=40,
                ),
            ],

            requirements=[
                SubjectRequirement(
                    section_id="10A",
                    subject_id="PHYSICS",
                    sessions_per_week=4,
                    session_duration=1,
                ),
            ],

            teaching_allocations=[
                TeachingAllocation(
                    teacher_id="T001",
                    section_id="10A",
                    subject_id="PHYSICS",
                ),
            ],
        )

def test_allocation_without_subject_requirement_is_rejected():
    with pytest.raises(
        ValidationError,
        match="No subject requirement exists",
    ):
        SchoolContext(
            school=create_school(),
            teachers=[
                Teacher(
                    id="T001",
                    name="Rahul",
                    qualifications=[
                        Qualification(
                            subject_id="HISTORY",
                        ),
                    ],
                ),
            ],
            subjects=[
                Subject(
                    id="HISTORY",
                    name="History",
                ),
            ],
            sections=[
                Section(
                    id="10A",
                    class_name="10",
                    name="A",
                    student_count=40,
                ),
            ],
            requirements=[],
            teaching_allocations=[
                TeachingAllocation(
                    teacher_id="T001",
                    section_id="10A",
                    subject_id="HISTORY",
                ),
            ],
        )

def test_valid_subject_room_requirement():
    context = SchoolContext(
        school=create_school(),
        subjects=[
            Subject(
                id="PHY-LAB",
                name="Physics Practical",
            ),
        ],
        subject_room_requirements=[
            SubjectRoomRequirement(
                subject_id="PHY-LAB",
                capability="PHYSICS_LAB",
            ),
        ],
    )

    assert (
        context.subject_room_requirements[0].subject_id
        == "PHY-LAB"
    )

def test_unknown_subject_in_room_requirement_is_rejected():
    with pytest.raises(
        ValidationError,
        match="Unknown subject in room requirement",
    ):
        SchoolContext(
            school=create_school(),
            subject_room_requirements=[
                SubjectRoomRequirement(
                    subject_id="UNKNOWN",
                    capability="PHYSICS_LAB",
                ),
            ],
        )

def test_required_room_capability_exists():
    context = SchoolContext(
        school=create_school(),
        subjects=[
            Subject(
                id="PHY-LAB",
                name="Physics Practical",
            ),
        ],
        rooms=[
            Room(
                id="LAB01",
                name="Physics Lab",
                type="LAB",
                capacity=40,
                floor=1,
            ),
        ],
        room_capabilities=[
            RoomCapability(
                room_id="LAB01",
                capabilities=[
                    "PHYSICS_LAB",
                ],
            ),
        ],
        subject_room_requirements=[
            SubjectRoomRequirement(
                subject_id="PHY-LAB",
                capability="PHYSICS_LAB",
            ),
        ],
    )

    assert len(context.room_capabilities) == 1

def test_missing_required_room_capability_is_rejected():
    with pytest.raises(
        ValidationError,
        match="No room provides required capability",
    ):
        SchoolContext(
            school=create_school(),
            subjects=[
                Subject(
                    id="PHY-LAB",
                    name="Physics Practical",
                ),
            ],
            rooms=[
                Room(
                    id="LAB01",
                    name="Chemistry Lab",
                    type="LAB",
                    capacity=40,
                    floor=1,
                ),
            ],
            room_capabilities=[
                RoomCapability(
                    room_id="LAB01",
                    capabilities=[
                        "CHEMISTRY_LAB",
                    ],
                ),
            ],
            subject_room_requirements=[
                SubjectRoomRequirement(
                    subject_id="PHY-LAB",
                    capability="PHYSICS_LAB",
                ),
            ],
        )