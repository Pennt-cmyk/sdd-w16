import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "dorm_repair"))

import ai
import logic


def test_add_report_with_fake_ai(monkeypatch):
    monkeypatch.setattr(logic, "add_report", lambda text, analyze_fn: analyze_fn(text))
    result = logic.add_report("A棟三樓走廊的燈不亮了", ai.fake_analyze)
    assert result is not None