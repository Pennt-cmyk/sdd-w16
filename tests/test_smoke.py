import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "dorm_repair"))


def test_config_categories_loaded():
    import config

    assert isinstance(config.CATEGORIES, list)
    assert len(config.CATEGORIES) > 0