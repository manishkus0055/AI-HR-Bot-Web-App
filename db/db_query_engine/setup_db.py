# CHATBOTWEBAPP/db/db_query_engine/setup_db.py
import sqlite3
import os
from config.db_config.organization_db_config import org_db_config

def setup_organization_db():
    db_path = org_db_config.DEFAULT_DB_PATH
    db_dir = os.path.dirname(db_path)
    if db_dir:
        os.makedirs(db_dir, exist_ok=True)

    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    # Create Employees Table with strict constraints
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS employees (
            employee_id INTEGER PRIMARY KEY AUTOINCREMENT,
            full_name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            role TEXT CHECK(role IN ('CEO', 'Manager', 'Employee', 'Admin')),
            manager_id INTEGER,
            age INTEGER,
            attendance_rate REAL,
            absent_days INTEGER DEFAULT 0,
            total_leave_allotted INTEGER,
            sick_leave_used INTEGER DEFAULT 0,
            casual_leave_used INTEGER DEFAULT 0,
            paid_leave_used INTEGER DEFAULT 0,
            remaining_leave INTEGER CHECK(remaining_leave >= 0),
            performance_rating TEXT,
            FOREIGN KEY (manager_id) REFERENCES employees (employee_id)
        )
    ''')

    # Transactional Tracking Table to support Leave Workflow Orchestration
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS leave_requests (
            request_id INTEGER PRIMARY KEY AUTOINCREMENT,
            employee_id INTEGER NOT NULL,
            leave_type TEXT CHECK(leave_type IN ('sick', 'casual', 'paid')),
            from_date TEXT NOT NULL,
            to_date TEXT NOT NULL,
            days_requested INTEGER NOT NULL,
            reason TEXT,
            status TEXT CHECK(status IN ('pending', 'approved', 'rejected')) DEFAULT 'pending',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (employee_id) REFERENCES employees (employee_id)
        )
    ''')

    # Seed fresh data for operational test scenarios
    cursor.execute("DELETE FROM leave_requests")
    cursor.execute("DELETE FROM employees")

    cursor.execute('''
        INSERT INTO employees (full_name, email, role, manager_id, age, attendance_rate, total_leave_allotted, remaining_leave)
        VALUES ('Manish CEO', 'ceo@company.com', 'CEO', NULL, 45, 99.0, 30, 30)
    ''')
    ceo_id = cursor.lastrowid

    for i in range(1, 4):
        cursor.execute('''
            INSERT INTO employees (full_name, email, role, manager_id, age, attendance_rate, total_leave_allotted, remaining_leave)
            VALUES (?, ?, 'Manager', ?, 35, 95.0, 25, 25)
        ''', (f'Manager {i}', f'manager{i}@company.com', ceo_id))
        
        manager_id = cursor.lastrowid

        for j in range(1, 8):
            emp_name = f"Emp_{j}_under_M{i}"
            emp_email = f"employee_{i}_{j}@company.com"
            cursor.execute('''
                INSERT INTO employees (full_name, email, role, manager_id, age, attendance_rate, total_leave_allotted, remaining_leave)
                VALUES (?, ?, 'Employee', ?, 25, 92.0, 20, 20)
            ''', (emp_name, emp_email, manager_id))

    conn.commit()
    conn.close()
    print(f"Database successfully initialized at: {db_path}")

if __name__ == "__main__":
    setup_organization_db()