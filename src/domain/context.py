from pydantic import BaseModel, Field, model_validator

from src.domain.availability import TeacherAvailability
from src.domain.qualification import Qualification
from src.domain.room import Room
from src.domain.room_capability import RoomCapability
from src.domain.school import School
from src.domain.section import Section
from src.domain.subject import Subject
from src.domain.subject_requirement import SubjectRequirement
from src.domain.teacher import Teacher
from src.domain.teaching_allocation import TeachingAllocation
from src.domain.timetable_assignment import TimetableAssignment
from src.domain.workload import TeacherWorkload
from src.domain.restriction import TeacherRestriction
from src.domain.subject_room_requirement import SubjectRoomRequirement


class SchoolContext(BaseModel):
    school: School

    teachers: list[Teacher] = Field(default_factory=list)
    subjects: list[Subject] = Field(default_factory=list)
    sections: list[Section] = Field(default_factory=list)
    rooms: list[Room] = Field(default_factory=list)

    qualifications: list[Qualification] = Field(default_factory=list)
    availability: list[TeacherAvailability] = Field(default_factory=list)
    workloads: list[TeacherWorkload] = Field(default_factory=list)
    restrictions: list[TeacherRestriction] = Field(default_factory=list)

    room_capabilities: list[RoomCapability] = Field(
        default_factory=list
    )

    requirements: list[SubjectRequirement] = Field(
        default_factory=list
    )

    teaching_allocations: list[TeachingAllocation] = Field(
        default_factory=list
    )

    assignments: list[TimetableAssignment] = Field(
        default_factory=list
    )

    subject_room_requirements: list[SubjectRoomRequirement] = Field(
        default_factory=list
    )

    @model_validator(mode="after")
    def validate_unique_ids(self):
        self._validate_unique_ids(
            self.teachers,
            "teacher",
        )

        self._validate_unique_ids(
            self.subjects,
            "subject",
        )

        self._validate_unique_ids(
            self.sections,
            "section",
        )

        self._validate_unique_ids(
            self.rooms,
            "room",
        )

        return self

    @model_validator(mode="after")
    def validate_references(self):
        teacher_ids = {
            teacher.id
            for teacher in self.teachers
        }

        subject_ids = {
            subject.id
            for subject in self.subjects
        }

        section_ids = {
            section.id
            for section in self.sections
        }

        room_ids = {
            room.id
            for room in self.rooms
        }

        for requirement in self.requirements:
            if requirement.section_id not in section_ids:
                raise ValueError(
                    f"Unknown section in requirement: "
                    f"{requirement.section_id}"
                )

            if requirement.subject_id not in subject_ids:
                raise ValueError(
                    f"Unknown subject in requirement: "
                    f"{requirement.subject_id}"
                )

        for allocation in self.teaching_allocations:
            if allocation.teacher_id not in teacher_ids:
                raise ValueError(
                    f"Unknown teacher in allocation: "
                    f"{allocation.teacher_id}"
                )

            if allocation.section_id not in section_ids:
                raise ValueError(
                    f"Unknown section in allocation: "
                    f"{allocation.section_id}"
                )

            if allocation.subject_id not in subject_ids:
                raise ValueError(
                    f"Unknown subject in allocation: "
                    f"{allocation.subject_id}"
                )

        for assignment in self.assignments:
            if assignment.teacher_id not in teacher_ids:
                raise ValueError(
                    f"Unknown teacher in assignment: "
                    f"{assignment.teacher_id}"
                )

            if assignment.section_id not in section_ids:
                raise ValueError(
                    f"Unknown section in assignment: "
                    f"{assignment.section_id}"
                )

            if assignment.subject_id not in subject_ids:
                raise ValueError(
                    f"Unknown subject in assignment: "
                    f"{assignment.subject_id}"
                )

            if assignment.room_id not in room_ids:
                raise ValueError(
                    f"Unknown room in assignment: "
                    f"{assignment.room_id}"
                )

        for room_requirement in self.subject_room_requirements:
            if room_requirement.subject_id not in subject_ids:
                raise ValueError(
                    f"Unknown subject in room requirement: "
                    f"{room_requirement.subject_id}"
                )

        return self

    @model_validator(mode="after")
    def validate_teaching_qualifications(self):
        teacher_qualifications = {
            teacher.id: {
                qualification.subject_id
                for qualification in teacher.qualifications
            }
            for teacher in self.teachers
        }

        for allocation in self.teaching_allocations:
            qualified_subjects = teacher_qualifications.get(
                allocation.teacher_id,
                set(),
            )

            if allocation.subject_id not in qualified_subjects:
                raise ValueError(
                    f"Teacher '{allocation.teacher_id}' "
                    f"is not qualified to teach "
                    f"subject '{allocation.subject_id}'"
                )

        return self

    @model_validator(mode="after")
    def validate_teaching_allocation_requirements(self):
        required_subjects = {
            (
                requirement.section_id,
                requirement.subject_id,
            )
            for requirement in self.requirements
        }

        for allocation in self.teaching_allocations:
            key = (
                allocation.section_id,
                allocation.subject_id,
            )

            if key not in required_subjects:
                raise ValueError(
                    f"No subject requirement exists for "
                    f"section '{allocation.section_id}' "
                    f"and subject '{allocation.subject_id}'"
                )

        for room_capability in self.room_capabilities:
            if room_capability.room_id not in room_ids:
                raise ValueError(
                    f"Unknown room in room capability: "
                    f"{room_capability.room_id}"
                )

        return self

    @model_validator(mode="after")
    def validate_room_capabilities(self):
        available_capabilities = {
            capability
            for room_capability in self.room_capabilities
            for capability in room_capability.capabilities
        }

        for requirement in self.subject_room_requirements:
            if requirement.required:
                if requirement.capability not in available_capabilities:
                    raise ValueError(
                        f"No room provides required capability "
                        f"'{requirement.capability}' "
                        f"for subject '{requirement.subject_id}'"
                    )

        return self

    @staticmethod
    def _validate_unique_ids(items, entity_name: str):
        ids = [item.id for item in items]

        if len(ids) != len(set(ids)):
            raise ValueError(
                f"{entity_name} IDs must be unique"
            )