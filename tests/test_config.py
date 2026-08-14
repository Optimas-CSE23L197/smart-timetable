from src.config.loader import load_config


def test_load_school_config():
    config = load_config("config/school_small.json")

    assert config.school.name == "Demo School"
    assert len(config.sections) == 4
    assert len(config.subjects) == 4
    assert len(config.teachers) == 4