# CHATBOTWEBAPP/backend/orchestrator.py
from gptbot.core.intent_handler import IntentHandler
from gptbot.services.gpt_chat_log_services import GPTChatLogServices
from gptbot.services.information_services import InformationServices
from gptbot.services.leave_services import LeaveService
from gptbot.services.leave_request_send import LeaveRequestSendService

class HRInternalChatbotEngineOrchestrator:
    """Central structural boundary framework coordinating request pipelines."""
    
    def __init__(self):
        self.intent_handler = IntentHandler()
        self.chat_logs_service = GPTChatLogServices()
        self.info_service = InformationServices()
        self.leave_service = LeaveService()
        self.notify_service = LeaveRequestSendService()

    def handle_session_input(self, session_id: str, current_user_email: str, user_raw_input: str) -> str:
        profile_res = self.info_service.get_user_profile(current_user_email)
        if profile_res["status"] == "error":
            return profile_res["message"]
        
        user_record = profile_res["data"]
        emp_id = user_record["employee_id"]
        role = user_record["role"]

        history_ctx = self.chat_logs_service.get_history(session_id)
        intent_payload = self.intent_handler.understand_intent(history_ctx, user_raw_input, role)
        action = intent_payload["intent"]
        params = intent_payload["params"]

        self.chat_logs_service.append_and_save_message(session_id, emp_id, current_user_email, "user", user_raw_input)

        execution_data = {"status": "error", "message": "Action processing executed."}
        
        if action == "apply_leave":
            execution_data = self.leave_service.process_leave_request(
                email=current_user_email,
                leave_type=params.get("leave_type", "casual"),
                from_date=params.get("from_date", ""),
                to_date=params.get("to_date", ""),
                reason=params.get("reason", "Not specified")
            )
            if execution_data.get("status") == "success":
                route_data = self.notify_service.prepare_request_routing(current_user_email)
                if route_data["status"] == "success":
                    email_body = (
                        f"Dear {route_data['manager_name']},\n\n"
                        f"An automated leave application has been submitted by {route_data['employee_name']}.\n"
                        f"Details: {execution_data['message']}\n"
                        f"Reason provided: {params.get('reason', 'Not specified')}\n\n"
                        f"Please log in to your dashboard to approve or reject this request."
                    )
                    self.notify_service.send_notification(
                        channel="email",
                        recipient=route_data["manager_email"],
                        content=email_body
                    )

        elif action == "check_attendance_today":
            execution_data = {"status": "success", "message": f"Your current tracked profile attendance rate stands at {user_record['attendance_rate']}% with {user_record['absent_days']} absent days recorded."}

        elif action == "my_leaves":
            execution_data = {"status": "success", "message": f"Allotted leave: {user_record['total_leave_allotted']} days. Remaining balance: {user_record['remaining_leave']} days."}

        elif action == "check_pending_leaves":
            execution_data = self.leave_service.get_pending_approvals(current_user_email)

        elif action == "approve_leave":
            execution_data = self.leave_service.process_manager_action(current_user_email, params.get("request_id"), "approve")

        elif action == "reject_leave":
            execution_data = self.leave_service.process_manager_action(current_user_email, params.get("request_id"), "reject")

        else:
            execution_data = {"status": "success", "message": "General conversational fallback processing requested."}

        final_response = self.intent_handler.generate_response(action, execution_data, user_raw_input)
        self.chat_logs_service.append_and_save_message(session_id, emp_id, current_user_email, "assistant", final_response)
        
        return final_response