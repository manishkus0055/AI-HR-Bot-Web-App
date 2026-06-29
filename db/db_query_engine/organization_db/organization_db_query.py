# CHATBOTWEBAPP/db/db_query_engine/organization_db/organization_db_query.py
import sqlite3
from typing import Dict, Any, List, Optional
from config.db_config.organization_db_config import org_db_config

class OrganizationQueryEngine:
    def __init__(self, db_path: str = None):
        self.db_path = db_path or org_db_config.DEFAULT_DB_PATH

    def _execute_query(self, query: str, params: tuple = ()) -> List[Dict[str, Any]]:
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        try:
            cursor.execute(query, params)
            rows = cursor.fetchall()
            return [dict(row) for row in rows]
        finally:
            conn.close()

    def get_employee_by_email(self, email: str) -> Optional[Dict[str, Any]]:
        query = "SELECT * FROM employees WHERE email = ?;"
        results = self._execute_query(query, (email,))
        return results[0] if results else None
    
    def get_team_by_manager_id(self, manager_id: int) -> List[Dict[str, Any]]:
        query = "SELECT * FROM employees WHERE manager_id = ?;"
        return self._execute_query(query, (manager_id,))
    
    def get_all_employees(self) -> List[Dict[str, Any]]:
        query = "SELECT * FROM employees;"
        return self._execute_query(query)

    def create_leave_request(self, employee_id: int, leave_type: str, from_date: str, to_date: str, days: int, reason: str) -> bool:
        query = """
            INSERT INTO leave_requests (employee_id, leave_type, from_date, to_date, days_requested, reason, status)
            VALUES (?, ?, ?, ?, ?, ?, 'pending')
        """
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        try:
            cursor.execute(query, (employee_id, leave_type, from_date, to_date, days, reason))
            conn.commit()
            return cursor.rowcount > 0
        except sqlite3.Error:
            return False
        finally:
            conn.close()

    def get_pending_requests_by_manager(self, manager_id: int) -> List[Dict[str, Any]]:
        query = """
            SELECT r.*, e.full_name as employee_name FROM leave_requests r
            JOIN employees e ON r.employee_id = e.employee_id
            WHERE e.manager_id = ? AND r.status = 'pending'
        """
        return self._execute_query(query, (manager_id,))

    def get_leave_request_by_id(self, request_id: int) -> Optional[Dict[str, Any]]:
        query = "SELECT * FROM leave_requests WHERE request_id = ?;"
        results = self._execute_query(query, (request_id,))
        return results[0] if results else None

    def update_leave_status_transactional(self, request_id: int, target_status: str, employee_id: int, leave_type: str, days: int) -> bool:
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        try:
            cursor.execute("BEGIN TRANSACTION;")
            
            cursor.execute("UPDATE leave_requests SET status = ? WHERE request_id = ? AND status = 'pending';", (target_status, request_id))
            if cursor.rowcount == 0:
                conn.rollback()
                return False

            if target_status == "approved":
                casual_used = days if leave_type == 'casual' else 0
                sick_used = days if leave_type == 'sick' else 0
                paid_used = days if leave_type == 'paid' else 0

                query = f"""
                UPDATE employees
                SET casual_leave_used = casual_leave_used + ?,
                    sick_leave_used = sick_leave_used + ?,
                    paid_leave_used = paid_leave_used + ?,
                    remaining_leave = remaining_leave - ?
                WHERE employee_id = ? AND remaining_leave >= ?;
                """
                cursor.execute(query, (casual_used, sick_used, paid_used, days, employee_id, days))
                if cursor.rowcount == 0:
                    conn.rollback()
                    return False
            
            conn.commit()
            return True
        except sqlite3.Error:
            conn.rollback()
            return False
        finally:
            conn.close()