import json
from pathlib import Path


def export_timetable(result, config, output_path):
    output = {
        "school": config.school.name,
        "working_days": config.school.working_days,
        "periods_per_day": config.school.periods_per_day,
        "timetable": [],
    }

    for section in config.sections:

        section_data = {
            "section": section.id,
            "days": [],
        }

        for day_index, day_name in enumerate(
            config.school.working_days
        ):

            periods = []

            for period_index in range(
                config.school.periods_per_day
            ):

                subject = result[
                    (
                        section.id,
                        day_index,
                        period_index,
                    )
                ]

                periods.append(
                    {
                        "period": period_index + 1,
                        "subject": subject,
                    }
                )

            section_data["days"].append(
                {
                    "day": day_name,
                    "periods": periods,
                }
            )

        output["timetable"].append(section_data)

    path = Path(output_path)

    path.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    with path.open(
        "w",
        encoding="utf-8",
    ) as file:

        json.dump(
            output,
            file,
            indent=2,
        )