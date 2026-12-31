# AI 宿舍報修系統

用一句話描述問題，AI 判斷類別、緊急程度和棟別並建立報修單。

## 執行方式

1. `pip install -r requirements.txt`
2. 把 `.env.example` 複製成 `.env`，填入自己的 Groq API key
3. `python app.py`（沒有 key 時可用 `python app.py --fake`）
