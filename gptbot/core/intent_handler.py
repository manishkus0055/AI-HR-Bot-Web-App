# CHATBOTWEBAPP/gptbot/core/intent_handler.py
import json
from datetime import datetime
from gptbot.core.gpt_client import groq_client

class IntentHandler:
    def __init__(self):
        self.tools_descriptions = """
        You are an HR Assistant. Analyze the dialogue context history along with the incoming message to choose exactly ONE of these actions:
        
        1. check_attendance_today - User wants to know today's attendance metrics.
        2. apply_leave - User wants to request time off (requires specific parameter structural validation metadata).
        3. my_leaves - User checks historical balances/allotments.
        4. check_pending_leaves - Manager checking pending leave approvals of subordinates.
        5. approve_leave - Manager approving an active request (requires explicit request_id parameter extraction).
        6. reject_leave - Manager rejecting an active request (requires explicit request_id parameter extraction).
        7. general_chat - Greetings, clarifications, or generic operational tracking context loops.
        
        Extraction Validation Requirements:
        - For apply_leave, extract: from_date (DD-MM-YYYY format), to_date (DD-MM-YYYY format), reason, leave_type (must map explicitly to: sick, casual, paid)
        - For approve_leave/reject_leave, extract request_id (integer numeric parsed directly)
        
        Respond ONLY with a valid JSON object matching this structural schema contract:
        {"intent": "action_name", "params": {...}, "confidence": 0.95}
        """
    
    def understand_intent(self, history_context: list, current_message: str, user_role: str) -> dict:
        history_snippet = "\n".join([f"{m['role'].upper()}: {m['content']}" for m in history_context if m['content'] != current_message][-5:])
        current_time_ctx = f"Current Date Context Reference: {datetime.now().strftime('%d-%m-%Y')}"

        prompt = f"""
        {self.tools_descriptions}

        {current_time_ctx}
        User Role Context: {user_role}
        
        Recent Conversation Context:
        {history_snippet}

        Incoming Message Evaluated: {current_message}

        Respond with valid JSON matching system schemas exactly.
        """

        try:
            response_text = groq_client.chat_completion(
                messages=[
                    {'role': 'system', 'content': 'You are a technical backend HR Intent Parser. Output valid JSON only.'},
                    {'role': 'user', 'content': prompt}
                ],
                response_format={'type': 'json_object'}
            )

            result = json.loads(response_text)
            return {
                'intent': result.get('intent', 'general_chat'),
                'params': result.get('params', {}),
                'confidence': result.get('confidence', 0.7)
            }
        except Exception as e:
            print(f"Intent parsing interface breakdown: {e}")
            return {'intent': 'general_chat', 'params': {}, 'confidence': 0.4}
        
    def generate_response(self, action: str, result_data: dict, original_message: str) -> str:
        base_message = result_data.get('message', 'Operation completed')
        prompt = f"""
        Original Request: "{original_message}"
        Action Executed: {action}
        Data Processing Layer Payload Result: {json.dumps(result_data)}
        
        Convert this data result payload into a warm, clear, highly professional HR assistant conversational response text.
        """
        try:
            return groq_client.chat_completion(
                messages=[
                    {"role": "system", "content": "You are a professional corporate HR assistant interface."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.6
            )
        except Exception as e:
            print(f"Response interface pipeline generation error: {e}")
            return base_message