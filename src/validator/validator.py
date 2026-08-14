from collections import defaultdict


def validate_timetable(config, timetable):
    """
    Independently validate a generated timetable.

    Returns:
        {
            "valid": bool,
            "errors": list[str],
            "warnings": list[str]
        }
    """

    errors = []
    warnings = []

    section_ids = {section.id for section in config.sections}
    subject_ids = {subject.id for subject in config.subjects}

    # ---------------------------------------------------------
    # 1. Validate timetable sections
    # ---------------------------------------------------------

    timetable_sections = {
        section_id
        for section_id, _, _ in timetable.keys()
    }

    missing_sections = section_ids - timetable_sections
    unknown_sections = timetable_sections - section_ids

    for section_id in sorted(missing_sections):
        errors.append(
            f"Missing timetable for section: {section_id}"
        )

    for section_id in sorted(unknown_sections):
        errors.append(
            f"Unknown section in timetable: {section_id}"
        )

    # ---------------------------------------------------------
    # 2. Validate every section/day/period exists
    # ---------------------------------------------------------

    expected_days = len(config.school.working_days)
    expected_periods = config.school.periods_per_day

    for section in config.sections:

        for day in range(expected_days):

            for period in range(expected_periods):

                key = (
                    section.id,
                    day,
                    period,
                )

                if key not in timetable:
                    errors.append(
                        f"Missing slot: "
                        f"{section.id}, day={day}, period={period + 1}"
                    )

    # ---------------------------------------------------------
    # 3. Validate subject IDs
    # ---------------------------------------------------------

    for key, subject_id in timetable.items():

        if subject_id == "__FREE__":
            continue

        if subject_id not in subject_ids:
            errors.append(
                f"Unknown subject '{subject_id}' "
                f"at slot {key}"
            )

    # ---------------------------------------------------------
    # 4. Validate weekly subject requirements
    # ---------------------------------------------------------

    actual_counts = defaultdict(int)

    for (section_id, day, period), subject_id in timetable.items():

        if subject_id == "__FREE__":
            continue

        actual_counts[
            (section_id, subject_id)
        ] += 1

    for requirement in config.requirements:

        key = (
            requirement.section,
            requirement.subject,
        )

        actual = actual_counts[key]
        expected = requirement.periods_per_week

        if actual != expected:

            errors.append(
                f"Wrong weekly count for "
                f"{requirement.section} / "
                f"{requirement.subject}: "
                f"expected {expected}, got {actual}"
            )

    # ---------------------------------------------------------
    # 5. Validate teacher conflicts
    # ---------------------------------------------------------

    teacher_assignments = defaultdict(list)

    for teacher in config.teachers:

        for section_id in teacher.sections:

            for subject_id in teacher.subjects:

                for day in range(expected_days):

                    for period in range(expected_periods):

                        key = (
                            section_id,
                            day,
                            period,
                        )

                        assigned_subject = timetable.get(key)

                        if assigned_subject == subject_id:

                            teacher_assignments[
                                (
                                    teacher.id,
                                    day,
                                    period,
                                )
                            ].append(section_id)

    for (
        teacher_id,
        day,
        period,
    ), sections in teacher_assignments.items():

        if len(sections) > 1:

            errors.append(
                f"Teacher conflict: "
                f"{teacher_id} is assigned to "
                f"{', '.join(sections)} "
                f"at day={day}, period={period + 1}"
            )

    # ---------------------------------------------------------
    # 6. Basic quality warnings
    # ---------------------------------------------------------

    for section in config.sections:

        for day in range(expected_days):

            subjects_today = []

            for period in range(expected_periods):

                subject_id = timetable.get(
                    (
                        section.id,
                        day,
                        period,
                    )
                )

                if subject_id and subject_id != "__FREE__":
                    subjects_today.append(subject_id)

            if not subjects_today:
                warnings.append(
                    f"{section.id} has no classes on "
                    f"{config.school.working_days[day]}"
                )

    return {
        "valid": len(errors) == 0,
        "errors": errors,
        "warnings": warnings,
    }