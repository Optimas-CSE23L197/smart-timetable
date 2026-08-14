from ortools.sat.python import cp_model


def add_section_constraints(model, config, schedule, subject_index):
    """
    Ensure every section has exactly one subject
    in every available period.

    The variable itself already guarantees one subject,
    so this function currently exists as a clear boundary
    for future section-level constraints.
    """

    # No additional constraint is required here yet.
    # Each schedule variable is already exactly one subject.


def add_subject_requirement_constraints(
    model,
    config,
    schedule,
    subject_index,
):
    """
    Ensure every section receives exactly the required
    number of periods for each subject.
    """

    days = range(len(config.school.working_days))
    periods = range(config.school.periods_per_day)

    for requirement in config.requirements:
        section_id = requirement.section
        subject_id = requirement.subject
        required_count = requirement.periods_per_week

        subject_value = subject_index[subject_id]

        matching_slots = []

        for day in days:
            for period in periods:
                variable = schedule[(section_id, day, period)]

                is_subject = model.NewBoolVar(
                    f"{section_id}_{subject_id}_{day}_{period}"
                )

                model.Add(variable == subject_value).OnlyEnforceIf(is_subject)
                model.Add(variable != subject_value).OnlyEnforceIf(
                    is_subject.Not()
                )

                matching_slots.append(is_subject)

        model.Add(sum(matching_slots) == required_count)

def add_teacher_conflict_constraints(
    model,
    config,
    schedule,
    subject_index,
):
    """
    A teacher cannot teach two sections at the same time.

    A teacher is only considered for the sections explicitly
    assigned to that teacher.
    """

    days = range(len(config.school.working_days))
    periods = range(config.school.periods_per_day)

    for day in days:
        for period in periods:

            for teacher in config.teachers:

                teacher_assignments = []

                for section_id in teacher.sections:

                    for subject_id in teacher.subjects:

                        subject_value = subject_index[subject_id]

                        variable = schedule[
                            (section_id, day, period)
                        ]

                        is_teaching = model.NewBoolVar(
                            f"teacher_{teacher.id}_"
                            f"{section_id}_{day}_{period}_"
                            f"{subject_id}"
                        )

                        model.Add(
                            variable == subject_value
                        ).OnlyEnforceIf(is_teaching)

                        model.Add(
                            variable != subject_value
                        ).OnlyEnforceIf(
                            is_teaching.Not()
                        )

                        teacher_assignments.append(
                            is_teaching
                        )

                model.Add(
                    sum(teacher_assignments) <= 1
                )