# CHATBOTWEBAPP/gptbot/core/gpt_client.py
from groq import Groq
from config.gptbot_config.gpt_client_config import groq_settings

class GroqClient:
    """Wrapper for Engine Architecture System Calls"""

    def __init__(self):
        self.client = Groq(api_key=groq_settings.GROQ_API_KEY)
    
    def chat_completion(self, messages: list, temperature: float = None, max_tokens: int = None, response_format: dict = None) -> str:
        """Executes interface calls directly through structural orchestration layers."""
        try:
            completion = self.client.chat.completions.create(
                model=groq_settings.MODEL,
                messages=messages,
                temperature=temperature if temperature is not None else groq_settings.TEMPERATURE,
                max_tokens=max_tokens or groq_settings.MAX_TOKENS,
                response_format=response_format or {'type': 'text'}
            )
            return completion.choices[0].message.content
        except Exception as e:
            print(f"Groq Engine Execution Fault: {e}")
            raise

groq_client = GroqClient()