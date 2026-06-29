# CHATBOTWEBAPP/config/db_config/organization_db_config.py
import os

class OrganizationDBConfig:
    """Centralized database configuration for Corporate HR Employee Records"""
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    DEFAULT_DB_PATH = os.path.join(BASE_DIR, "db", "db_query_engine", "organization.db")

org_db_config = OrganizationDBConfig()