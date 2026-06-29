# CHATBOTWEBAPP/config/db_config/gpt_chat_log_db_config.py
import os

class GPTChatLogDBConfig:
    """Centralized database configuration for GPT Chat History Logs"""
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    DEFAULT_DB_PATH = os.path.join(BASE_DIR, "db", "db_query_engine", "chat_log_db", "chat_history.db")

gpt_db_config = GPTChatLogDBConfig()