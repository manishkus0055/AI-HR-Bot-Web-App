# CHATBOTWEBAPP/gptbot/services/leave_services.py
from datetime import datetime
from db.db_query_engine.organization_db.organization_db_query import OrganizationQueryEngine

class LeaveService:
    def __init__(self):
        self.db_engine = OrganizationQueryEngine()

    def calculate_days_delta(self, from_date_str: str, to_date_str: str) -> int:
        """Parses inputs safely across standard formatting boundaries."""
        for fmt in ('%d-%m-%Y', '%Y-%m-%d'):
            try:
                start = datetime.strptime(str(from_date_str).strip(), fmt)
                end = datetime.strptime(str(to_date_str).strip(), fmt)
                delta = (end - start).days + 1
                return max(delta, 0)
            except ValueError:
                continue
        return -1

    def process_leave_request(self, email: str, leave_type: str, from_date: str, to_date: str, reason: str = "") -> dict:
        user = self.db_engine.get_employee_by_email(email)
        if not user:
            return {"status": "error", "message": "Employee record not found."}
        
        type_clean = str(leave_type).lower().strip()
        if type_clean not in ['casual', 'sick', 'paid']:
            return {"status": "error", "message": f"Unsupported leave type category: '{leave_type}'."}

        days_requested = self.calculate_days_delta(from_date, to_date)
        if days_requested <= 0:
            return {"status": "error", "message": f"Invalid timeline values: check dates configuration parsing bounds ('{from_date}' to '{to_date}')."}

        if user['remaining_leave'] < days_requested:
            return {
                "status": "error",
                "message": f"Inadequate balance structure. Requested: {days_requested}, Available: {user['remaining_leave']}."
            }
        
        created = self.db_engine.create_leave_request(user['employee_id'], type_clean, from_date, to_date, days_requested, reason)
        if created:
            return {
                "status": "success",
                "message": f"Leave request for {days_requested} day(s) of {type_clean} leave successfully generated and routed for approval.",
                "days": days_requested
            }
        return {"status": "error", "message": "Transactional creation failure within database logic."}

    def process_manager_action(self, manager_email: str, request_id: any, decision: str) -> dict:
        manager = self.db_engine.get_employee_by_email(manager_email)
        if not manager or manager['role'] not in ['CEO', 'Manager', 'Admin']:
            return {"status": "error", "message": "Access Denied: Insufficient processing credentials."}

        try:
            req_id_int = int(request_id)
        except (ValueError, TypeError):
            return {"status": "error", "message": f"Invalid format signature parsing Request ID token: '{request_id}'"}

        request = self.db_engine.get_leave_request_by_id(req_id_int)
        if not request:
            return {"status": "error", "message": f"Active Leave Request #{req_id_int} does not exist."}

        subordinate = next((u for u in self.db_engine.get_all_employees() if u['employee_id'] == request['employee_id']), None)
        if not subordinate or (manager['role'] == 'Manager' and subordinate['manager_id'] != manager['employee_id']):
            return {"status": "error", "message": "Access Denied: Operation restricted to the designated supervisor line path."}

        target_status = "approved" if decision == "approve" else "rejected"
        success = self.db_engine.update_leave_status_transactional(
            request_id=req_id_int,
            target_status=target_status,
            employee_id=request['employee_id'],
            leave_type=request['leave_type'],
            days=request['days_requested']
        )

        if success:
            return {"status": "success", "message": f"Leave request #{req_id_int} successfully status flagged as: {target_status}."}
        return {"status": "error", "message": "Database validation rejected transaction execution processing logic loop."}

    def get_pending_approvals(self, manager_email: str) -> dict:
        manager = self.db_engine.get_employee_by_email(manager_email)
        if not manager or manager['role'] not in ['CEO', 'Manager', 'Admin']:
            return {"status": "error", "message": "Access Denied: Supervisor validation credentials missing."}

        requests = self.db_engine.get_pending_requests_by_manager(manager['employee_id'])
        if not requests:
            return {"status": "success", "message": "No pending leave requests awaiting approval at this time.", "requests": []}
        
        summary = "; ".join([f"ID: {r['request_id']} | User: {r['employee_name']} | Type: {r['leave_type']} | Days: {r['days_requested']}" for r in requests])
        return {"status": "success", "message": f"Pending requests discovered: {summary}", "requests": requests}