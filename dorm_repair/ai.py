"""AI 呼叫與解讀。"""
import os

from dotenv import load_dotenv

import config

SYSTEM_PROMPT = (
    "你是宿舍報修分類員。只回一行，格式是：類別|緊急程度|棟別，例如 水電|中|A棟。\n"
    f"類別只能是：{'、'.join(config.CATEGORIES)}。\n"
    f"緊急程度只能是：{'、'.join(config.URGENCIES)}。\n"
    f"棟別只能是：{'、'.join(config.BUILDINGS)}。\n"
    f"看不出是什麼問題時，類別填{config.UNKNOWN}；"
    f"是具體問題但不屬於其他類別時，類別填其他。\n"
    f"描述沒有提到棟別時，棟別填{config.UNKNOWN}，不可以猜。\n"
    "描述中有漏水、停電、跳電時，緊急程度一律為高。"
)


def parse_reply(reply):
    """把 AI 回覆整理成欄位；格式不對就丟出 ValueError。"""
    lines = (reply or "").strip().splitlines()
    parts = [p.strip() for p in lines[0].split("|")] if lines else []
    if len(parts) != 3:
        raise ValueError(f"AI 回覆格式錯誤：{reply!r}")
    category, urgency, building = parts
    return {
        "category": category if category in config.CATEGORIES else config.UNKNOWN,
        "urgency": urgency if urgency in config.URGENCIES else config.DEFAULT_URGENCY,
        "building": building if building in config.BUILDINGS else config.UNKNOWN,
    }


def _api_key():
    load_dotenv()
    key = os.getenv("GROQ_API_KEY")
    if not key:
        try:  # Colab 左側「密鑰」
            from google.colab import userdata
            key = userdata.get("GROQ_API_KEY")
        except Exception:
            pass
    if not key:
        raise RuntimeError("找不到 GROQ_API_KEY")
    return key


def analyze(description):
    from groq import Groq  # 用到才載入，測試時不需要 Groq

    client = Groq(api_key=_api_key(), timeout=20)
    response = client.chat.completions.create(
        model=config.MODEL,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": description},
        ],
        temperature=0,
        reasoning_effort="low",
    )
    return parse_reply(response.choices[0].message.content)


def fake_analyze(description):
    """假的 AI：用關鍵字判斷，不連網路。"""
    keywords = {"水電": ["燈", "水", "電"], "網路": ["網路", "wifi"], "家具": ["桌", "椅", "床", "櫃"]}
    category = next(
        (name for name, words in keywords.items() if any(w in description.lower() for w in words)),
        config.UNKNOWN,
    )
    building = next((b for b in config.BUILDINGS if b in description), config.UNKNOWN)
    return parse_reply(f"{category}|{config.DEFAULT_URGENCY}|{building}")
