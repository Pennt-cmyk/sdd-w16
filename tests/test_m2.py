import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "dorm_repair"))

import ai
import db
import logic


def test_m2_add_report_success(tmp_path):
    """使用假 AI 測試新增報修成功與 24 小時聯絡訊息"""
    db_file = str(tmp_path / "test_dorm.db")
    db.init_db(db_file)
    msg = logic.add_report("A棟三樓走廊的燈不亮了", ai.fake_analyze, db_file=db_file)
    assert "已建立報修單" in msg
    assert "A棟＋水電" in msg
    assert "維修人員將於 24 小時內聯絡。" in msg


def test_m2_add_report_empty(tmp_path):
    """測試空白輸入會回傳提示訊息"""
    db_file = str(tmp_path / "test_dorm.db")
    db.init_db(db_file)
    msg = logic.add_report("   ", ai.fake_analyze, db_file=db_file)
    assert msg == "請輸入報修內容。"


def test_m2_change_status_done_cannot_modify(tmp_path):
    """測試已完成的報修單不能再修改狀態"""
    db_file = str(tmp_path / "test_dorm.db")
    db.init_db(db_file)
    logic.add_report("B棟網路斷線", ai.fake_analyze, db_file=db_file)
    assert logic.change_status(1, "已完成", db_file=db_file) == "1 號狀態已改為 已完成。"
    assert logic.change_status(1, "處理中", db_file=db_file) == "1 號已完成，不能再修改。"
