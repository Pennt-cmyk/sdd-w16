"""成員 3 任務 6：使用假 AI 測試 ai.py。"""
import sys
from pathlib import Path
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "dorm_repair"))

import ai  # noqa: E402
import config  # noqa: E402


def fake_ai(reply_text):
    """回傳固定字串的假 AI，不呼叫真實 Groq。"""
    def _ask(_user_text):
        return reply_text
    return _ask


def test_parse_reply_with_fake_ai():
    ask = fake_ai("水電|高|A棟")
    result = ai.parse_reply(ask("A棟三樓走廊漏水"))
    assert result == {
        "category": "水電",
        "urgency": "高",
        "building": "A棟",
    }


def test_parse_reply_invalid_format_raises():
    ask = fake_ai("格式錯誤的回覆")
    with pytest.raises(ValueError):
        ai.parse_reply(ask("隨便一句話"))


def test_parse_reply_unknown_values():
    ask = fake_ai("不存在的類別|怪怪程度|Z棟")
    result = ai.parse_reply(ask("不知道在哪裡壞了"))
    assert result["category"] == config.UNKNOWN
    assert result["urgency"] == config.DEFAULT_URGENCY
    assert result["building"] == config.UNKNOWN


def test_system_prompt_has_high_urgency_rule():
    assert "漏水" in ai.SYSTEM_PROMPT
    assert "停電" in ai.SYSTEM_PROMPT
    assert "跳電" in ai.SYSTEM_PROMPT