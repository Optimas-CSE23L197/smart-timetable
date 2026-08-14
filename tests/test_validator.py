from src.config.loader import load_config
from src.solver.solve import solve_timetable
from src.validator.validator import validate_timetable


def test_generated_timetable_is_valid():

    config = load_config(
        "config/school_small.json"
    )

    timetable = solve_timetable(config)

    result = validate_timetable(
        config,
        timetable,
    )

    assert result["valid"] is True
    assert result["errors"] == []

def test_validator_detects_wrong_subject_count():

    config = load_config(
        "config/school_small.json"
    )

    timetable = solve_timetable(config)

    # Find one Maths slot in 5A and corrupt it.
    for key, subject in timetable.items():

        if (
            key[0] == "5A"
            and subject == "MATH"
        ):
            timetable[key] = "__FREE__"
            break

    result = validate_timetable(
        config,
        timetable,
    )

    assert result["valid"] is False

    assert any(
        "5A / MATH" in error
        for error in result["errors"]
    )

def test_validator_detects_teacher_conflict():

    config = load_config(
        "config/school_small.json"
    )

    timetable = solve_timetable(config)

    # Rahul teaches Maths to 5A and 5B.
    # Force both sections to have Maths
    # at the exact same slot.
    timetable[("5A", 0, 0)] = "MATH"
    timetable[("5B", 0, 0)] = "MATH"

    result = validate_timetable(
        config,
        timetable,
    )

    assert result["valid"] is False

    assert any(
        "Teacher conflict" in error
        for error in result["errors"]
    )    