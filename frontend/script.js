
const moodButtons = document.querySelectorAll(".mood-btn");
const userInput = document.getElementById("userInput");
const sendBtn = document.getElementById("sendBtn");
const chatMessages = document.getElementById("chatMessages");

let selectedMood = "neutral";

// Mood selection
moodButtons.forEach(function(button) {

    button.addEventListener("click", function() {

        moodButtons.forEach(function(btn) {
            btn.classList.remove("active");
        });

        button.classList.add("active");

        selectedMood = button.dataset.mood;

    });

});


// Display messages
function displayMessage(message, sender) {

    const messageElement = document.createElement("div");

    messageElement.classList.add("message");

    if (sender === "user") {
        messageElement.classList.add("user-message");
    } else {
        messageElement.classList.add("bot-message");
    }

    messageElement.textContent = message;

    chatMessages.appendChild(messageElement);

}


// Send message to backend
async function sendMessage() {

    const message = userInput.value.trim();

    if (message === "") {
        return;
    }

    displayMessage(message, "user");

    userInput.value = "";

    try {

        const response = await fetch("http://127.0.0.1:8000/chat", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                user_message: message,
                mood: selectedMood
            })

        });

        if (!response.ok) {
            throw new Error("Backend request failed");
        }

        const data = await response.json();

        displayMessage(data.response, "bot");

    } catch (error) {

        console.error("Error:", error);

        displayMessage(
            "Sorry, something went wrong. Please try again.",
            "bot"
        );

    }

}


// Send button
sendBtn.addEventListener("click", sendMessage);


// Enter key
userInput.addEventListener("keydown", function(event) {

    if (event.key === "Enter") {
        sendMessage();
    }

});

const newChatBtn = document.querySelector(".new-chat");

newChatBtn.addEventListener("click", function() {

    // Clear all chat messages
    chatMessages.innerHTML = "";

    // Clear input field
    userInput.value = "";

    // Reset selected mood
    selectedMood = "neutral";

    // Remove active class from all mood buttons
    moodButtons.forEach(function(button) {
        button.classList.remove("active");
    });

});