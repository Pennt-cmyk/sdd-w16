import os
from pathlib import Path
import ai
import db
import logic

OUT_DIR = Path(__file__).resolve().parents[1] / "_site"
OUT_DIR.mkdir(parents=True, exist_ok=True)
DEMO_DB = str(OUT_DIR / "demo.db")

if os.path.exists(DEMO_DB):
    os.remove(DEMO_DB)

db.init_db(DEMO_DB)

samples = [
    "A棟三樓走廊的燈不亮了",
    "B棟二樓宿舍網路斷線無法連線",
    "C棟一樓交誼廳椅子壞掉了",
]

logs = []
for text in samples:
    reply = logic.add_report(text, ai.fake_analyze, db_file=DEMO_DB)
    logs.append((text, reply))

tickets, _ = logic.query_reports("全部", db_file=DEMO_DB)

rows_html = "".join(
    f"<tr><td>{t['id']}</td><td>{t['building']}</td><td>{t['category']}</td>"
    f"<td>{t['urgency']}</td><td>{t['description']}</td><td>{t['status']}</td></tr>"
    for t in tickets
)

logs_html = "".join(
    f"<tr><td>{q}</td><td>{a}</td></tr>" for q, a in logs
)

html = f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
  <meta charset="UTF-8">
  <title>AI 宿舍報修系統（靜態展示版）</title>
  <style>
    body {{ font-family: sans-serif; max-width: 900px; margin: 2rem auto; padding: 0 1rem; }}
    table {{ border-collapse: collapse; width: 100%; margin-bottom: 2rem; }}
    th, td {{ border: 1px solid #ccc; padding: 8px 12px; text-align: left; }}
    th {{ background-color: #f4f4f4; }}
  </style>
</head>
<body>
  <h1>AI 宿舍報修系統（GitHub Pages 靜態展示）</h1>
  <h2>示範報修對話紀錄</h2>
  <table>
    <tr><th>住戶描述</th><th>系統建立回覆</th></tr>
    {logs_html}
  </table>
  <h2>目前報修單列表（依緊急程度排序）</h2>
  <table>
    <tr><th>單號</th><th>棟別</th><th>類別</th><th>緊急程度</th><th>問題描述</th><th>狀態</th></tr>
    {rows_html}
  </table>
</body>
</html>
"""

(OUT_DIR / "index.html").write_text(html, encoding="utf-8")
if os.path.exists(DEMO_DB):
    os.remove(DEMO_DB)
print("Static site built successfully at _site/index.html")

