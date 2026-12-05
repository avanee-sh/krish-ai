/* KRISH-AI Enhanced - JavaScript Frontend (Fixed Version) */

let lastAIResponse = "";
let lastUserInput = "";
let lastCategory = "";

const messagesContainer = document.getElementById("messagesContainer");
const userInput = document.getElementById("userInput");
const sendBtn = document.getElementById("sendBtn");
const conversationList = document.getElementById("conversationList");
const ratingGroup = document.getElementById("ratingGroup");
const typingIndicator = document.getElementById("typingIndicator");
const statsContent = document.getElementById("statsContent");

// Initialize when DOM is ready
document.addEventListener("DOMContentLoaded", () => {
    loadStats();
    loadHistory();

    // Focus input immediately
    if (userInput) {
        userInput.focus();
    }

    // Send on Enter (not Shift+Enter)
    if (userInput) {
        userInput.addEventListener("keydown", (e) => {
            if (e.key === "Enter" && !e.shiftKey) {
                e.preventDefault();
                sendMessage();
            }
        });

        // Auto-resize textarea
        userInput.addEventListener("input", function () {
            this.style.height = "auto";
            this.style.height = this.scrollHeight + "px";
        });
    }

    // Send button click
    if (sendBtn) {
        sendBtn.addEventListener("click", sendMessage);
    }

    // Rating buttons
    document.querySelectorAll(".rating-btn").forEach(btn => {
        btn.addEventListener("click", () => {
            const rating = btn.getAttribute("data-rating");
            rateResponse(parseInt(rating));
        });
    });
});

// Send message
async function sendMessage() {
    if (!userInput) return;
    const text = userInput.value.trim();
    if (!text) return;

    // Add user message immediately
    addMessage(text, "user");
    lastUserInput = text;
    userInput.value = "";
    userInput.style.height = "auto";
    userInput.focus(); // Keep focus on input

    // Show typing indicator
    showTyping();
    ratingGroup.style.display = "none";

    try {
        const response = await fetch("/api/chat", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ message: text }),
        });

        const data = await response.json();

        // Hide typing
        hideTyping();

        // Add AI response
        addMessage(data.response, "ai", data.category, data.confidence);

        // Store for rating
        lastAIResponse = data.response;
        lastCategory = data.category;

        // Show rating
        ratingGroup.style.display = "flex";

        // Scroll to bottom
        scrollToBottom();

    } catch (error) {
        hideTyping();
        addMessage("Sorry, I'm having trouble connecting. Please make sure the server is running.", "ai");
        console.error("Error:", error);
    }
}

// Add message to chat
function addMessage(text, type, category = "", confidence = 0) {
    if (!messagesContainer) return;

    const div = document.createElement("div");
    div.className = `message ${type}-message`;

    const time = new Date().toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" });

    if (type === "user") {
        div.innerHTML = `
            <div class="message-content">
                <p>${escapeHtml(text)}</p>
                <span class="message-time">${time}</span>
            </div>
        `;
    } else {
        const confidenceBadge = confidence > 0
            ? `<span style="font-size:10px; color:#666; margin-left:8px;">Confidence: ${(confidence * 100).toFixed(0)}%</span>`
            : "";
        div.innerHTML = `
            <div class="avatar">🤖</div>
            <div class="message-content">
                <p>${escapeHtml(text)}${confidenceBadge}</p>
                <span class="message-time">${time}</span>
            </div>
        `;
    }

    messagesContainer.appendChild(div);
    scrollToBottom();

    // Add to sidebar
    addToConversationList(text, type);
}

// Show typing indicator
function showTyping() {
    if (typingIndicator) typingIndicator.style.display = "flex";
    scrollToBottom();
}

// Hide typing indicator
function hideTyping() {
    if (typingIndicator) typingIndicator.style.display = "none";
}

// Scroll to bottom
function scrollToBottom() {
    if (messagesContainer) {
        setTimeout(() => {
            messagesContainer.scrollTop = messagesContainer.scrollHeight;
        }, 100);
    }
}

// Add to conversation list
function addToConversationList(text, type) {
    if (!conversationList) return;
    const li = document.createElement("li");
    li.textContent = type === "user" ? text : text.substring(0, 40) + "...";
    conversationList.prepend(li);
}

// Load conversation history
async function loadHistory() {
    try {
        const response = await fetch("/api/history?limit=10");
        const data = await response.json();
        data.conversations.forEach(conv => {
            addToConversationList(conv.user_input, "user");
        });
    } catch (e) {
        console.error("Failed to load history:", e);
    }
}

// Load stats
async function loadStats() {
    try {
        const response = await fetch("/api/stats");
        const data = await response.json();
        document.getElementById("statTotal").textContent = data.total_conversations || 0;
        document.getElementById("statRating").textContent = data.average_rating || 0;
        document.getElementById("statConfidence").textContent = (data.average_confidence || 0) + "%";
    } catch (e) {
        console.error("Failed to load stats:", e);
    }
}

// Toggle stats panel
function toggleStats() {
    const content = document.getElementById("statsContent");
    const toggle = document.querySelector(".stats-toggle");
    if (content && toggle) {
        if (content.style.display === "none") {
            content.style.display = "block";
            toggle.textContent = "▲";
        } else {
            content.style.display = "none";
            toggle.textContent = "▼";
        }
    }
}

// Rate response
async function rateResponse(rating) {
    try {
        await fetch("/api/feedback", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({
                user_input: lastUserInput,
                ai_response: lastAIResponse,
                rating: rating,
                category: lastCategory,
            }),
        });
        if (ratingGroup) ratingGroup.style.display = "none";
        loadStats();
    } catch (e) {
        console.error("Failed to save feedback:", e);
    }
}

// Clear history
async function clearHistory() {
    if (!confirm("Clear all conversation history?")) return;
    try {
        await fetch("/api/clear", { method: "POST" });
        if (messagesContainer) messagesContainer.innerHTML = "";
        if (conversationList) conversationList.innerHTML = "";
        loadStats();
    } catch (e) {
        console.error("Failed to clear history:", e);
    }
}

// Escape HTML
function escapeHtml(text) {
    const div = document.createElement("div");
    div.textContent = text;
    return div.innerHTML;
}