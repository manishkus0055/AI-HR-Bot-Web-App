# CHATBOTWEBAPP/config/db_config/email_config.py
import os
from dotenv import load_dotenv

load_dotenv()

class EmailSettings:
    """Configuration settings for the automated SMTP Email Dispatch Service"""
    SMTP_SERVER = "smtp.gmail.com"
    SMTP_PORT = 587
    
    SENDER_EMAIL = os.getenv("SMTP_SENDER_EMAIL")
    SENDER_PASSWORD = os.getenv("SMTP_SENDER_PASSWORD")

email_settings = EmailSettings()