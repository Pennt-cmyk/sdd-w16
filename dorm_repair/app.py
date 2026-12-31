"""介面層：只有 Gradio 畫面。"""
import sys

import gradio as gr

import ai
import config
import db
import logic

HEADERS = ["單號", "描述", "類別", "緊急程度", "棟別", "狀態"]
KEYS = ["id", "description", "category", "urgency", "building", "status"]
analyze = ai.fake_analyze if "--fake" in sys.argv else ai.analyze


def on_add(description):
    return logic.add_report(description, analyze)


def on_query(category):
    tickets, message = logic.query_reports(category)
    rows = [[t[key] for key in KEYS] for t in tickets] or [[""] * len(KEYS)]
    return gr.update(value=rows), message


def build_ui():
    with gr.Blocks(title="AI 宿舍報修系統") as demo:
        gr.Markdown("# AI 宿舍報修系統")
        gr.Markdown("使用說明：可勾選是否使用假 AI 模式；填寫報修描述後送出，再到「查詢報修單」篩選或更新狀態。")
        with gr.Tab("新增報修"):
            description = gr.Textbox(label="問題描述", lines=3,
                                     placeholder="例如：A棟三樓走廊的燈不亮了")
            add_button = gr.Button("送出報修", variant="primary")
            add_message = gr.Textbox(label="結果", interactive=False)
            add_button.click(on_add, description, add_message)

        with gr.Tab("查詢報修單"):
            category = gr.Dropdown([config.ALL] + config.CATEGORIES,
                                   value=config.ALL, label="類別")
            query_button = gr.Button("查詢")
            query_message = gr.Textbox(label="訊息", interactive=False)
            table = gr.Dataframe(headers=HEADERS, interactive=False, wrap=True)
            query_button.click(on_query, category, [table, query_message])

        with gr.Tab("更新狀態"):
            ticket_id = gr.Number(label="單號", value=None, precision=None)
            status = gr.Dropdown(config.STATUSES, value=None, label="新狀態")
            update_button = gr.Button("更新")
            update_message = gr.Textbox(label="結果", interactive=False)
            update_button.click(logic.change_status, [ticket_id, status], update_message)
    return demo


if __name__ == "__main__":
    db.init_db(config.DB_FILE)
    build_ui().launch()
