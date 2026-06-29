// CHATBOTWEBAPP/frontend/js/api.js

class HRApiClient {
    /**
     * Reusable network client engine mapping API resource channels.
     * @param {string} baseUrl - Origin mapping path prefix.
     */
    constructor(baseUrl = '') {
        this.baseUrl = baseUrl;
    }

    /**
     * Executes transaction-safe POST requests straight into our Flask runtime endpoints.
     * @param {string} sessionId - Persistent conversational tracking identifier.
     * @param {string} employeeEmail - Header profile state validation email tracking target.
     * @param {string} messageText - Unprocessed raw string interaction buffer.
     * @returns {Promise<object>} Returns server JSON object payloads directly.
     */
    async sendChatMessage(sessionId, employeeEmail, messageText) {
        const targetUrl = `${this.baseUrl}/api/chat`;
        const initialPayload = {
            session_id: sessionId,
            email: employeeEmail,
            message: messageText
        };

        try {
            const response = await fetch(targetUrl, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify(initialPayload)
            });

            const parsedResult = await response.json();
            
            if (!response.ok) {
                throw new Error(parsedResult.message || `Server responded with status exception: ${response.status}`);
            }

            return parsedResult;
        } catch (networkError) {
            console.error("[API CLIENT FAULT] Failed pipeline dispatch network operations:", networkError);
            throw networkError;
        }
    }
}

// Instantiate and export a singleton client to be shared cleanly across runtime bindings
const hrApiClient = new HRApiClient();