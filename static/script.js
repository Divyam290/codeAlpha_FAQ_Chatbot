
const chatBox = document.getElementById("chatBox");
const userInput = document.getElementById("userInput");

// Display message in chat
function addMessage(message, className) {

    const messageDiv = document.createElement("div");

    messageDiv.classList.add("message", className);

    messageDiv.textContent = message;

    chatBox.appendChild(messageDiv);

    chatBox.scrollTop = chatBox.scrollHeight;
}

// Send message to chatbot
async function sendMessage() {

    const message = userInput.value.trim();

    if (message === "") {
        return;
    }

    // Display user message
    addMessage(message, "user-message");

    userInput.value = "";

    try {

        const response = await fetch("/chat", {
            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                message: message
            })
        });

        const data = await response.json();

        // Display chatbot answer
        addMessage(data.answer, "bot-message");

    }

    catch (error) {

        addMessage(
            "Sorry! Something went wrong. Please try again.",
            "bot-message"
        );

        console.error("Error:", error);
    }
}

// Send message using Enter key
userInput.addEventListener("keydown", function(event) {

    if (event.key === "Enter") {
        sendMessage();
    }

});
