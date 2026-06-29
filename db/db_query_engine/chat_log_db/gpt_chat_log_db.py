# CHATBOTWEBAPP/db/db_query_engine/chat_log_db/gpt_chat_log_db.py
import sqlite3
import json
import os
from datetime import datetime
from config.db_config.gpt_chat_log_db_config import gpt_db_config

class GPTChatLogDB:
    def __init__(self, db_path: str = None):
        self.db_path = db_path or gpt_db_config.DEFAULT_DB_PATH
        self._init_db()

    def _init_db(self):
        db_dir = os.path.dirname(self.db_path)
        if db_dir:
            os.makedirs(db_dir, exist_ok=True)

        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS chat_logs (
                session_id TEXT PRIMARY KEY,
                employee_id INTEGER NOT NULL,
                email TEXT NOT NULL,
                conversation_history TEXT NOT NULL,
                last_updated TEXT NOT NULL
            )
        ''')
        conn.commit()
        conn.close()

    def get_chat_history(self, session_id: str) -> list:
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute("SELECT conversation_history FROM chat_logs WHERE session_id = ?", (session_id,))
        row = cursor.fetchone()
        conn.close()
        return json.loads(row[0]) if row else []

    def save_chat_history(self, session_id: str, employee_id: int, email: str, history_list: list):
        json_history = json.dumps(history_list)
        current_time = datetime.now().isoformat()

        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('''
            INSERT OR REPLACE INTO chat_logs (session_id, employee_id, email, conversation_history, last_updated)
            VALUES (?, ?, ?, ?, ?)
        ''', (session_id, int(employee_id), email, json_history, current_time))
        conn.commit()
        conn.close()

    def admin_get_all_logs_by_employee(self, target_employee_id: int) -> list:
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute("SELECT session_id, conversation_history, last_updated FROM chat_logs WHERE employee_id = ?", (int(target_employee_id),))
        rows = cursor.fetchall()
        conn.close()
        return [{"session_id": r[0], "history": json.loads(r[1]), "date": r[2]} for r in rows]