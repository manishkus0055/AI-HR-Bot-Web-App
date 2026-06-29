# CHATBOTWEBAPP/gptbot/services/leave_request_send.py
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from db.db_query_engine.organization_db.organization_db_query import OrganizationQueryEngine
from config.db_config.email_config import email_settings

class LeaveRequestSendService:
    def __init__(self):
        self.db_engine = OrganizationQueryEngine()
        
        self.SMTP_SERVER = email_settings.SMTP_SERVER
        self.SMTP_PORT = email_settings.SMTP_PORT
        self.SENDER_EMAIL = email_settings.SENDER_EMAIL
        self.SENDER_PASSWORD = email_settings.SENDER_PASSWORD

    def prepare_request_routing(self, employee_email: str) -> dict:
        employee = self.db_engine.get_employee_by_email(employee_email)
        if not employee:
            return {"status": "error", "message": "Employee not found."}
        
        if not employee['manager_id']:
            return {"status": "error", "message": "No manager assigned to this user role."}
        
        all_users = self.db_engine.get_all_employees()
        manager = next((u for u in all_users if u['employee_id'] == employee['manager_id']), None)

        if not manager:
            return {"status": "error", "message": "Manager contact records are completely missing."}

        return {
            "status": "success",
            "employee_name": employee['full_name'],
            "manager_name": manager['full_name'],
            "manager_email": manager['email']
        }
    
    def send_notification(self, channel: str, recipient: str, content: str) -> bool:
        """Enforces a strict email-only policy and connects to the live server gateways."""
        channel_lower = channel.lower().strip()
        if channel_lower != 'email':
            print(f"[REJECTED TRANSPORT] Channel '{channel}' blocked. System restricted to Email only.")
            return False
            
        if not self.SENDER_EMAIL or not self.SENDER_PASSWORD:
            print("[SMTP INITIALIZATION ERROR] Missing sender credentials configurations inside environment state boundaries.")
            return False

        msg = MIMEMultipart()
        msg['From'] = self.SENDER_EMAIL
        msg['To'] = recipient
        msg['Subject'] = "URGENT ACTION REQUIRED: HR Leave Workflow Processing Update"
        
        msg.attach(MIMEText(content, 'plain'))
        
        try:
            print(f"\n[SMTP CLIENT] Opening TLS connection gateway to {self.SMTP_SERVER}...")
            server = smtplib.SMTP(self.SMTP_SERVER, self.SMTP_PORT)
            server.starttls()
            
            print(f"[SMTP CLIENT] Authenticating credentials login for user: {self.SENDER_EMAIL}...")
            server.login(self.SENDER_EMAIL, self.SENDER_PASSWORD)
            
            print(f"[SMTP CLIENT] Sending text payload directly to inbox of: {recipient}...")
            server.sendmail(self.SENDER_EMAIL, recipient, msg.as_string())
            server.quit()
            
            print(f"LIVE PRODUCTION EMAIL DISPATCHED SUCCESSFUL: Delivered straight to {recipient}\n")
            return True
            
        except Exception as smtp_err:
            print(f"\n[SMTP GATEWAY NETWORK ERROR] Could not deliver email directly to inbox: {smtp_err}")
            print(">> Check credentials state configuration settings or local firewalls configurations.")
            print(">> [MOCK SYSTEM FALLBACK PRINTING OUTBOX TEMPLATE]:")
            print(f"To:      {recipient}\nBody:\n{content}")
            return False