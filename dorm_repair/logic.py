"""應用邏輯：檢查、訊息、排序、狀態規則。"""
import config
import db


def add_report(description, analyze, db_file=config.DB_FILE):
    text = (description or "").strip()
    if not text:
        return "請輸入報修內容。"
    if len(text) > config.MAX_LENGTH:
        return f"描述太長，請在 {config.MAX_LENGTH} 字以內。"
    try:
        result = analyze(text)
    except Exception as error:
        print("AI 呼叫失敗：", type(error).__name__, error)
        return "AI 暫時無法回應，請稍後再試。"
    if result["category"] == config.UNKNOWN:
        return "請說明是什麼問題（例如：水電、網路、家具）。"
    if result["building"] == config.UNKNOWN:
        return "請說明在哪一棟（例如：A棟、B棟）。"
    ticket_id = db.insert_ticket(
        db_file, text, result["category"], result["urgency"],
        result["building"], config.NEW_STATUS,
    )
    return (f"已建立報修單 {ticket_id} 號：{result['building']}＋{result['category']}（緊急程度：{result['urgency']}）。維修人員將於 24 小時內聯絡。")



def query_reports(category, db_file=config.DB_FILE):
    """回傳 (排序後的報修單, 訊息)。"""
    tickets = db.list_tickets(db_file, None if category == config.ALL else category)
    tickets.sort(key=lambda t: (config.URGENCIES.index(t["urgency"]), t["id"]))
    return tickets, "" if tickets else "目前沒有符合的報修單。"


def change_status(ticket_id, status, db_file=config.DB_FILE):
    if ticket_id is None:
        return "請輸入單號。"
    if ticket_id != int(ticket_id) or not 0 < ticket_id < 2**63:
        return f"找不到 {ticket_id} 號報修單。"
    ticket_id = int(ticket_id)
    ticket = db.get_ticket(db_file, ticket_id)
    if ticket is None:
        return f"找不到 {ticket_id} 號報修單。。"
    if status not in config.STATUSES:
        return "請選擇正確的狀態。"
    if ticket["status"] == config.DONE_STATUS:
        return f"{ticket_id} 號已完成，不能再修改。"
    db.update_status(db_file, ticket_id, status)
    return f"{ticket_id} 號狀態已改為 {status}。"
