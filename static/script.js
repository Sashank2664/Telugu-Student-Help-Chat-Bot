const chatMessages = document.getElementById('chatMessages');
const messageInput = document.getElementById('messageInput');
const sendButton = document.getElementById('sendButton');
const chatForm = document.getElementById('chatForm');
const typingIndicator = document.getElementById('typingIndicator');

// Auto-resize textarea
messageInput.addEventListener('input', function() {
    this.style.height = 'auto';
    this.style.height = Math.min(this.scrollHeight, 120) + 'px';
});

// Handle form submission
chatForm.addEventListener('submit', function(e) {
    e.preventDefault();
    const message = messageInput.value.trim();
    if (message) {
        sendMessage(message);
        messageInput.value = '';
        messageInput.style.height = 'auto';
    }
});

// Quick message buttons
function sendQuickMessage(message) {
    sendMessage(message);
}

function sendMessage(message) {
    // Add user message
    addMessage(message, 'user');
    
    // Show typing indicator
    showTypingIndicator();
    
    // Disable input
    setInputState(false);
    
    // Send to server
    fetch('/chat', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({ message: message })
    })
    .then(response => response.json())
    .then(data => {
        hideTypingIndicator();
        addMessage(data.reply, 'bot', data.category);
        setInputState(true);
    })
    .catch(error => {
        hideTypingIndicator();
        addMessage('క్షమించండి, లోపం జరిగింది. దయచేసి మళ్లీ ప్రయత్నించండి.', 'bot');
        setInputState(true);
        console.error('Error:', error);
    });
}

function addMessage(text, sender, category = null) {
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${sender}`;
    
    const avatar = document.createElement('div');
    avatar.className = 'message-avatar';
    avatar.textContent = sender === 'user' ? 'మీ' : '🤖';
    
    const content = document.createElement('div');
    content.className = 'message-content';
    content.textContent = text;
    
    if (category && sender === 'bot') {
        const badge = document.createElement('div');
        badge.className = `category-badge category-${category}`;
        badge.textContent = getCategoryName(category);
        content.appendChild(badge);
    }
    
    messageDiv.appendChild(avatar);
    messageDiv.appendChild(content);
    
    chatMessages.appendChild(messageDiv);
    chatMessages.scrollTop = chatMessages.scrollHeight;
}

function getCategoryName(category) {
    const categories = {
        'math': 'గణితం',
        'science': 'సైన్స్',
        'social': 'సామాజిక శాస్త్రం',
        'career': 'వృత్తి సలహా',
        'motivation': 'ప్రేరణ',
        'exam_tips': 'పరీక్ష సిద్ధత',
        'general': 'సాధారణ'
    };
    return categories[category] || 'సాధారణ';
}

function showTypingIndicator() {
    typingIndicator.style.display = 'block';
    chatMessages.scrollTop = chatMessages.scrollHeight;
}

function hideTypingIndicator() {
    typingIndicator.style.display = 'none';
}

function setInputState(enabled) {
    messageInput.disabled = !enabled;
    sendButton.disabled = !enabled;
    if (enabled) {
        messageInput.focus();
    }
}

// Focus input on load
messageInput.focus();