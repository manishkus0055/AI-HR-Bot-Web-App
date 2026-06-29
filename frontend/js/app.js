// CHATBOTWEBAPP/frontend/js/app.js

document.addEventListener("DOMContentLoaded", () => {
    // Acquire interface DOM pointer hooks cleanly
    const chatForm = document.getElementById("chatForm");
    const userInput = document.getElementById("userInput");
    const chatBox = document.getElementById("chatBox");
    const userEmailInput = document.getElementById("userEmail");

    // Initialize an isolated, persistent tracking session token for this window iteration context
    const currentSessionId = `session_token_str_${Date.now()}`;

    /**
     * Appends a message bubble directly inside the viewport frame.
     * @param {string} type - 'user' | 'assistant' | 'system'
     * @param {string} content - Text block to render inside message grids.
     */
    function appendMessageElement(type, content) {
        const messageContainer = document.createElement("div");
        messageContainer.classList.add("message", `${type}-msg`);

        const bubbleElement = document.createElement("div");
        bubbleElement.classList.add("msg-bubble");
        bubbleElement.textContent = content;

        messageContainer.appendChild(bubbleElement);
        chatBox.appendChild(messageContainer);

        // Instantly force UI viewport focus straight down to catch fresh text layouts smoothly
        chatBox.scrollTop = chatBox.scrollHeight;
    }

    // Capture interface form submission events cleanly
    chatForm.addEventListener("submit", async (event) => {
        event.preventDefault();

        const rawMessage = userInput.value.trim();
        const activeSimulatedEmail = userEmailInput.value.trim();

        if (!rawMessage || !activeSimulatedEmail) return;

        // 1. Instantly display user input turn locally inside UI panels
        appendMessageElement("user", rawMessage);
        userInput.value = ""; // Flush buffer fields quickly

        // 2. Render an inline typing loading bubble to maintain tracking responsiveness
        appendMessageElement("system", "Thinking...");
        const loadingIndicatorNode = chatBox.lastChild;

        try {
            // 3. Dispatch data across network using our decoupled reusable API client class wrapper
            const apiResponseData = await hrApiClient.sendChatMessage(
                currentSessionId,
                activeSimulatedEmail,
                rawMessage
            );

            // 4. Tear down typing indicators gracefully
            loadingIndicatorNode.remove();

            // 5. Append generated natural language text payloads cleanly
            appendMessageElement("assistant", apiResponseData.response);

        } catch (errorPipelineException) {
            // Error Handling UI Feedback Block
            loadingIndicatorNode.remove();
            appendMessageElement("system", `⚠️ Execution Error Interface Breakdown: ${errorPipelineException.message}`);
        }
    });
});