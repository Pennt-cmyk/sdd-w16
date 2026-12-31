# AI 宿舍報修系統

用一句話描述問題，AI 判斷類別、緊急程度和棟別並建立報修單。

## 執行方式

1. `pip install -r requirements.txt`
2. 把 `.env.example` 複製成 `.env`，填入自己的 Groq API key
3. `python app.py`（沒有 key 時可用 `python app.py --fake`）

## 系統架構

本系統採用分層架構設計，各檔案職責如下：

- `config.py`（設定層）：存放問題類別、緊急程度、棟別、狀態清單、字數上限、模型名稱與資料庫檔名等設定。
- `ai.py`（AI 呼叫與解讀層）：讀取 API key、呼叫 Groq 模型解析報修內容，並提供測試用的假 AI。
- `db.py`（資料層）：負責 SQLite 資料庫建表與報修單的新增、查詢、更新等 SQL 操作。
- `logic.py`（應用邏輯層）：負責輸入內容與字數驗證、緊急程度排序規則、狀態流轉檢查與提示訊息。
- `app.py`（介面層）：建立 Gradio 網頁介面，提供新增報修、查詢報修單與更新狀態三個功能區塊。
