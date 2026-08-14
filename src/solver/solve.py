from ortools.sat.python import cp_model

from src.solver.variables import create_variables
from src.solver.constraints import (
    add_section_constraints,
    add_subject_requirement_constraints,
    add_teacher_conflict_constraints,
)


def solve_timetable(config):
    model = cp_model.CpModel()

    schedule, values = create_variables(model, config)

    subject_index = {
        value: index
        for index, value in enumerate(values)
    }

    add_section_constraints(
        model,
        config,
        schedule,
        subject_index,
    )

    add_subject_requirement_constraints(
        model,
        config,
        schedule,
        subject_index,
    )

    add_teacher_conflict_constraints(
        model,
        config,
        schedule,
        subject_index,
    )

    solver = cp_model.CpSolver()

    solver.parameters.max_time_in_seconds = 30

    status = solver.Solve(model)

    if status not in (
        cp_model.OPTIMAL,
        cp_model.FEASIBLE,
    ):
        raise RuntimeError(
            "No feasible timetable could be generated."
        )

    result = {}

    for key, variable in schedule.items():
        section_id, day, period = key

        result[key] = values[solver.Value(variable)]

    return result