# CHATBOTWEBAPP/gptbot/services/information_services.py
from db.db_query_engine.organization_db.organization_db_query import OrganizationQueryEngine
from db.db_query_engine.chat_log_db.gpt_chat_log_db import GPTChatLogDB

class InformationServices:
    def __init__(self):
        self.db_engine = OrganizationQueryEngine()
        self.log_db = GPTChatLogDB()
    
    def get_user_profile(self, email: str) -> dict:
        user = self.db_engine.get_employee_by_email(email)
        if not user:
            return {"status": "error", "message": "Employee not found."}
        return {"status": "success", "data": user}
    
    def get_subordinate_team(self, requester_email: str, target_manager_email: str) -> dict:
        requester = self.db_engine.get_employee_by_email(requester_email)
        if not requester or requester['role'] not in ['CEO', 'Manager', 'Admin']:
            return {"status": "error", "message": "Access Denied: Insufficient privilege controls."}
        
        if requester['role'] == 'Manager' and requester_email != target_manager_email:
            return {"status": "error", "message": "Access Denied: Cross-branch manager traversal blocked."}

        target = self.db_engine.get_employee_by_email(target_manager_email)
        if not target:
            return {"status": "error", "message": "Target manager record not located."}
            
        team = self.db_engine.get_team_by_manager_id(target['employee_id'])
        return {"status": "success", "manager_name": target['full_name'], "team": team}