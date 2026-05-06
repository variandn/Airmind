function toggleChat() {
    const body = document.getElementById('chat-body');
    const icon = document.getElementById('chat-toggle-icon');
    if (body.style.display === 'none') {
        body.style.display = 'flex';
        icon.textContent = '▼';
    } else {
        body.style.display = 'none';
        icon.textContent = '▲';
    }
}

async function sendMessage() {
    const input = document.getElementById('chat-input-field');
    const message = input.value.trim();
    if (!message) return;

    appendMessage('user', message);
    input.value = '';

    try {
        const response = await api.post('/chatbot/query', { message });
        appendMessage('bot', response.response);
    } catch (err) {
        appendMessage('bot', "Sorry, I'm having trouble connecting to the intelligence module.");
    }
}

function appendMessage(sender, text) {
    const chatMessages = document.getElementById('chat-messages');
    const msgDiv = document.createElement('div');
    msgDiv.className = `msg ${sender}`;
    msgDiv.textContent = text;
    chatMessages.appendChild(msgDiv);
    chatMessages.scrollTop = chatMessages.scrollHeight;
}

// Allow Enter key to send
document.getElementById('chat-input-field')?.addEventListener('keypress', (e) => {
    if (e.key === 'Enter') sendMessage();
});

// Real-time Notification Checker (Runs alongside dashboard updates)
function checkPredictions(forecastData) {
    const alertToast = document.getElementById('alert-toast');
    const alertMsg = document.getElementById('alert-msg');
    
    // Logic: If any prediction in the next 15 mins is > 35 ug/m3
    const imminentDanger = forecastData.forecast.slice(0, 3).find(f => f.value > 35);
    
    if (imminentDanger) {
        alertMsg.textContent = `Prediction: PM2.5 will hit ${imminentDanger.value} ug/m3 in ${imminentDanger.label}. Close your windows!`;
        alertToast.style.display = 'flex';
        
        // Auto-hide after 10 seconds
        setTimeout(() => { alertToast.style.display = 'none'; }, 10000);
    }
}
