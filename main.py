# CHATBOTWEBAPP/main.py
import sys
import os

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from db.db_query_engine.setup_db import setup_organization_db
from backend.routes import create_app

if __name__ == "__main__":
    print("[SYSTEM INIT] Bootstrapping Corporate Database Entities...")
    setup_organization_db()

    # Pull the port safely from the container mapping environment, fallback to 5000
    port = int(os.environ.get("PORT", 5000))
    
    # CRITICAL: host="0.0.0.0" breaks the container isolation wall!
    print(f"[SYSTEM INIT] Booting up Flask REST API Engine on port {port}...")
    app = create_app()
    app.run(host="0.0.0.0", port=port)