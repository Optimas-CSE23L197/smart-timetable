import argparse

from src.config.loader import load_config
from src.solver.solve import solve_timetable
from src.validator.validator import validate_timetable
from src.output.exporter import export_timetable


def main():
    parser = argparse.ArgumentParser(
        description="Smart Timetable Generator"
    )

    parser.add_argument(
        "--config",
        required=True,
        help="Path to school configuration JSON",
    )

    parser.add_argument(
        "--output",
        default="output/timetable.json",
        help="Output timetable path",
    )

    args = parser.parse_args()

    print("Loading configuration...")

    config = load_config(args.config)

    print(f"School: {config.school.name}")
    print(f"Sections: {len(config.sections)}")
    print(f"Teachers: {len(config.teachers)}")

    print("Generating timetable...")

    result = solve_timetable(config)

    print("Validating timetable...")

    validation = validate_timetable(
        config,
        result,
    )

    if not validation["valid"]:

        print()
        print("❌ TIMETABLE VALIDATION FAILED")

        for error in validation["errors"]:
            print(f"  • {error}")

        raise RuntimeError(
            "Generated timetable failed validation."
        )

    print("✓ Validation passed")

    if validation["warnings"]:

        print()
        print("Warnings:")

        for warning in validation["warnings"]:
            print(f"  ⚠ {warning}")

    export_timetable(
        result,
        config,
        args.output,
    )

    print()
    print("✓ Timetable generated successfully")
    print(f"✓ Output: {args.output}")


if __name__ == "__main__":
    main()