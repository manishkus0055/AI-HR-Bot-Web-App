# CHATBOTWEBAPP/config/gptbot_config/gpt_client_config.py
import os
from dotenv import load_dotenv

load_dotenv()

class GroqSettings:
    """Configuration settings for Groq LLM Inference Engine"""
    GROQ_API_KEY = os.getenv("GROQ_API_KEY") or os.getenv("GPT_API_KEY")

    # Architecture Models
    MODEL = "openai/gpt-oss-120b"
    TEMPERATURE = 0.1
    MAX_TOKENS = 1500

groq_settings = GroqSettings()