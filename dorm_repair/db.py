"""資料層：所有 SQL 都在這裡。"""
import sqlite3
from contextlib import closing

COLUMNS = "id, description, category, urgency, building, status"


def _run(db_file, sql, params=()):
    with closing(sqlite3.connect(db_file)) as conn:
        conn.row_factory = sqlite3.Row
        with conn:
            cursor = conn.execute(sql, params)
            return [dict(row) for row in cursor.fetchall()], cursor.lastrowid


def init_db(db_file):
    _run(db_file, """
        CREATE TABLE IF NOT EXISTS tickets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            description TEXT NOT NULL,
            category TEXT NOT NULL,
            urgency TEXT NOT NULL,
            building TEXT NOT NULL,
            status TEXT NOT NULL
        )""")


def insert_ticket(db_file, description, category, urgency, building, status):
    sql = ("INSERT INTO tickets (description, category, urgency, building, status) "
           "VALUES (?, ?, ?, ?, ?)")
    return _run(db_file, sql, (description, category, urgency, building, status))[1]


def get_ticket(db_file, ticket_id):
    rows = _run(db_file, f"SELECT {COLUMNS} FROM tickets WHERE id = ?", (ticket_id,))[0]
    return rows[0] if rows else None


def list_tickets(db_file, category=None):
    if category is None:
        return _run(db_file, f"SELECT {COLUMNS} FROM tickets")[0]
    return _run(db_file, f"SELECT {COLUMNS} FROM tickets WHERE category = ?", (category,))[0]


def update_status(db_file, ticket_id, status):
    _run(db_file, "UPDATE tickets SET status = ? WHERE id = ?", (status, ticket_id))
