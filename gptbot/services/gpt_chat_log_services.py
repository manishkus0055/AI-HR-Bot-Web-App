# CHATBOTWEBAPP/gptbot/services/gpt_chat_log_services.py
from db.db_query_engine.chat_log_db.gpt_chat_log_db import GPTChatLogDB

class GPTChatLogServices:
    def __init__(self):
        self.log_db = GPTChatLogDB()

    def get_history(self, session_id: str) -> list:
        return self.log_db.get_chat_history(session_id)

    def append_and_save_message(self, session_id: str, employee_id: int, email: str, role: str, content: str) -> list:
        current_history = self.log_db.get_chat_history(session_id)
        current_history.append({"role": role, "content": content})
        self.log_db.save_chat_history(session_id, employee_id, email, current_history)
        return current_history