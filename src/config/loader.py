import json
from pathlib import Path

from src.config.schema import SchoolConfig


def load_config(config_path: str) -> SchoolConfig:
    path = Path(config_path)

    if not path.exists():
        raise FileNotFoundError(f"Config file not found: {path}")

    with path.open("r", encoding="utf-8") as file:
        data = json.load(file)

    return SchoolConfig.model_validate(data)