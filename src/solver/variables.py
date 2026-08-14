from ortools.sat.python import cp_model


FREE = "__FREE__"


def create_variables(model: cp_model.CpModel, config):
    """
    Create timetable decision variables.

    Each section/day/period gets exactly one value:
        - a real subject
        - FREE
    """

    subjects = [subject.id for subject in config.subjects]
    values = subjects + [FREE]

    sections = [section.id for section in config.sections]
    days = range(len(config.school.working_days))
    periods = range(config.school.periods_per_day)

    schedule = {}

    for section_id in sections:
        for day in days:
            for period in periods:
                variable = model.NewIntVar(
                    0,
                    len(values) - 1,
                    f"subject_{section_id}_{day}_{period}",
                )

                schedule[(section_id, day, period)] = variable

    return schedule, values