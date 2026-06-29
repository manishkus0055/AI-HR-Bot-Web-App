# CHATBOTWEBAPP/backend/routes.py
from flask import Flask, request, jsonify, send_from_directory
import os

def create_app():
    from backend.orchestrator import HRInternalChatbotEngineOrchestrator

    frontend_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'frontend')
    app = Flask(__name__, static_folder=frontend_dir, static_url_path='')

    orchestrator = HRInternalChatbotEngineOrchestrator()

    @app.route('/')
    def serve_index():
        return send_from_directory(app.static_folder, 'index.html')

    @app.route('/<path:path>')
    def serve_static_files(path):
        return send_from_directory(app.static_folder, path)

    @app.route('/api/chat', methods=['POST'])
    def handle_chat_message():
        data = request.get_json() or {}
        session_id = data.get("session_id")
        email = data.get("email")
        message = data.get("message")

        if not all([session_id, email, message]):
            return jsonify({"status": "error", "message": "Missing required parameters."}), 400

        try:
            response_text = orchestrator.handle_session_input(
                session_id=str(session_id),
                current_user_email=str(email).strip(),
                user_raw_input=str(message).strip()
            )
            return jsonify({"status": "success", "response": response_text}), 200
        except Exception as err:
            return jsonify({"status": "error", "message": str(err)}), 500

    return app