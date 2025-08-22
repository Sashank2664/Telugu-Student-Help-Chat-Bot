from flask import Flask, render_template, request, jsonify
import requests
import json    
import os
from datetime import datetime

app = Flask(__name__)

# Configuration
GEMINI_API_KEY = os.getenv('GEMINI_API_KEY', 'AIzaSyApCW6TL9B3qV38GQ1UZpey0aqFgfKnt1Q')  # Add your API key here
GEMINI_API_URL = "https://generativelanguage.googleapis.com/v1/models/gemini-1.5-flash:generateContent"

# Fallback responses when API is unavailable
FALLBACK_RESPONSES = {
    "general": [
        "నమస్కారం! నేను చదువు మిత్రుడు. మీకు ఎలా సహాయపడగలను?",
        "స్వాగతం! మీ ప్రశ్నలకు సమాధానాలు ఇవ్వడానికి సిద్ధంగా ఉన్నాను.",
        "హలో! నేను మీ చదువు సహాయకుడు. ఏదైనా ప్రశ్న అడగండి."
    ],
    "math": [
        "గణితంలో సహాయం కావాలా? నేను మీకు సహాయపడగలను.",
        "గణిత సమస్యలను పరిష్కరించడంలో సహాయం కావాలా?",
        "గణితం గురించి ఏదైనా ప్రశ్న ఉందా?"
    ],
    "science": [
        "శాస్త్రీయ విషయాల గురించి తెలుసుకోవాలా?",
        "సైన్స్‌లో సహాయం కావాలా? నేను మీకు సహాయపడగలను.",
        "శాస్త్రీయ ప్రయోగాలు లేదా భావనల గురించి ప్రశ్నలు ఉన్నాయా?"
    ],
    "social": [
        "సామాజిక శాస్త్రం గురించి తెలుసుకోవాలా?",
        "చరిత్ర, భూగోళం లేదా పౌర శాస్త్రం గురించి ప్రశ్నలు ఉన్నాయా?",
        "సామాజిక శాస్త్రంలో సహాయం కావాలా?"
    ],
    "career": [
        "వృత్తి ఎంపిక గురించి సలహా కావాలా?",
        "భవిష్యత్ కెరీర్ గురించి ఆలోచిస్తున్నారా?",
        "వృత్తి మార్గదర్శనం కావాలా? నేను మీకు సహాయపడగలను."
    ],
    "motivation": [
        "ప్రేరణ కావాలా? మీరు చేయగలరు!",
        "ఒత్తిడి లేదా భయం ఉందా? నేను మీకు సహాయపడగలను.",
        "మీ లక్ష్యాలను సాధించడానికి ప్రేరణ కావాలా?"
    ],
    "exam_tips": [
        "పరీక్ష సిద్ధత గురించి సలహా కావాలా?",
        "పరీక్షలలో మంచి మార్కులు సాధించడానికి చిట్కాలు కావాలా?",
        "పరీక్ష ఒత్తిడిని నిర్వహించడానికి సహాయం కావాలా?"
    ]
}

# Telugu prompt templates for different categories
PROMPT_TEMPLATES = {
    "general": """నీవు చదువు మిత్రుడు (Chaduvu Mitra) - తెలుగు మాట్లాడే విద్యార్థులకు సహాయపడే AI సహాయకుడు. 
    నీవు మంచి, స్నేహపూర్వకమైన మరియు ప్రేరేపక ధోరణిలో సమాధానాలు ఇవ్వాలి.
    
    విద్యార్థి ప్రశ్న: {user_message}
    
    దయచేసి తెలుగులో సమాధానం ఇవ్వండి.""",
    
    "math": """నీవు గణిత శాస్త్ర ఉపాధ్యాయుడు. తెలుగు మాట్లాడే విద్యార్థులకు సరళమైన మరియు అర్థమయ్యే విధంగా గణితాన్ని బోధించు.
    
    విద్యార్థి ప్రశ్న: {user_message}
    
    దయచేసి తెలుగులో సమాధానం ఇవ్వండి.""",
    
    "science": """నీవు శాస్త్రీయ ఉపాధ్యాయుడు. తెలుగు మాట్లాడే విద్యార్థులకు సరళమైన మరియు ఆసక్తికరమైన విధంగా శాస్త్రాన్ని బోధించు.
    
    విద్యార్థి ప్రశ్న: {user_message}
    
    దయచేసి తెలుగులో సమాధానం ఇవ్వండి.""",
    
    "social": """నీవు సామాజిక శాస్త్ర ఉపాధ్యాయుడు. తెలుగు మాట్లాడే విద్యార్థులకు చరిత్ర, భూగోళం మరియు పౌర శాస్త్రాన్ని బోధించు.
    
    విద్యార్థి ప్రశ్న: {user_message}
    
    దయచేసి తెలుగులో సమాధానం ఇవ్వండి.""",
    
    "career": """నీవు వృత్తి సలహాదారుడు. తెలుగు మాట్లాడే విద్యార్థులకు వారి ఆసక్తులు మరియు నైపుణ్యాల ఆధారంగా వృత్తి ఎంపికల గురించి సలహా ఇవ్వు.
    
    విద్యార్థి ప్రశ్న: {user_message}
    
    దయచేసి తెలుగులో సమాధానం ఇవ్వండి.""",
    
    "motivation": """నీవు ప్రేరేపక ఉపాధ్యాయుడు. తెలుగు మాట్లాడే విద్యార్థులకు ప్రేరణ మరియు భావనాత్మక మద్దతు ఇవ్వు.
    
    విద్యార్థి ప్రశ్న: {user_message}
    
    దయచేసి తెలుగులో సమాధానం ఇవ్వండి.""",
    
    "exam_tips": """నీవు పరీక్ష సిద్ధత సలహాదారుడు. తెలుగు మాట్లాడే విద్యార్థులకు పరీక్ష సిద్ధత, సమయ నిర్వహణ మరియు ఒత్తిడి నిర్వహణ గురించి సలహా ఇవ్వు.
    
    విద్యార్థి ప్రశ్న: {user_message}
    
    దయచేసి తెలుగులో సమాధానం ఇవ్వండి."""
}

def categorize_message(message):
    """Categorize user message to select appropriate prompt template"""
    message_lower = message.lower()
    
    # Math keywords
    if any(word in message_lower for word in ['గణితం', 'math', 'లెక్క', 'సంఖ్య', 'అంకగణితం', 'బీజగణితం']):
        return "math"
    
    # Science keywords
    elif any(word in message_lower for word in ['సైన్స్', 'science', 'భౌతిక శాస్త్రం', 'రసాయన శాస్త్రం', 'జీవ శాస్త్రం']):
        return "science"
    
    # Social studies keywords
    elif any(word in message_lower for word in ['సామాజిక శాస్త్రం', 'social', 'చరిత్ర', 'భూగోళం', 'పౌర శాస్త్రం']):
        return "social"
    
    # Career keywords
    elif any(word in message_lower for word in ['వృత్తి', 'career', 'జాబ్', 'ఏమవ్వాలి', 'భవిష్యత్']):
        return "career"
    
    # Motivation keywords
    elif any(word in message_lower for word in ['ప్రేరణ', 'motivation', 'భయం', 'ఒత్తిడి', 'ఆందోళన']):
        return "motivation"
    
    # Exam tips keywords
    elif any(word in message_lower for word in ['పరీక్ష', 'exam', 'సిద్ధత', 'study', 'చదువు']):
        return "exam_tips"
    
    else:
        return "general"

def call_gemini_api(prompt):
    """Call Gemini API with the given prompt"""
    if GEMINI_API_KEY == 'YOUR_GEMINI_API_KEY_HERE':
        # Placeholder response when API key is not set
        return "🔑 దయచేసి మీ Gemini API కీని app.py ఫైల్‌లో జోడించండి. API కీ లేకుండా నేను సమాధానాలు ఇవ్వలేను."
    
    try:
        headers = {
            'Content-Type': 'application/json',
        }
        
        data = {
            "contents": [{
                "parts": [{
                    "text": prompt
                }]
            }],
            "generationConfig": {
                "temperature": 0.7,
                "topK": 40,
                "topP": 0.95,
                "maxOutputTokens": 1024,
            }
        }
        
        print(f"🔍 Calling Gemini API with URL: {GEMINI_API_URL}")
        print(f"🔑 Using API key: {GEMINI_API_KEY[:10]}...")
        
        response = requests.post(
            f"{GEMINI_API_URL}?key={GEMINI_API_KEY}",
            headers=headers,
            json=data,
            timeout=30
        )
        
        print(f"📡 API Response Status: {response.status_code}")
        
        if response.status_code == 200:
            result = response.json()
            print(f"📄 API Response: {result}")
            if 'candidates' in result and len(result['candidates']) > 0:
                return result['candidates'][0]['content']['parts'][0]['text']
            else:
                return "క్షమించండి, నేను సమాధానం ఇవ్వలేకపోయాను. దయచేసి మళ్లీ ప్రయత్నించండి."
        else:
            print(f"❌ API Error Response: {response.text}")
            error_message = response.text
            if "503" in str(response.status_code) or "overloaded" in error_message.lower():
                return "🔧 సర్వర్ ఒత్తిడిలో ఉంది. దయచేసి కొంత సమయం తర్వాత మళ్లీ ప్రయత్నించండి. (Server is temporarily overloaded)"
            elif "404" in str(response.status_code):
                return "🔑 API కీ లేదా మోడల్ సరైనది కాదు. దయచేసి మీ API కీని తనిఖీ చేయండి."
            else:
                return f"API లోపం: {response.status_code}. దయచేసి మళ్లీ ప్రయత్నించండి."
            
    except Exception as e:
        print(f"💥 Exception in API call: {str(e)}")
        return f"లోపం జరిగింది: {str(e)}. దయచేసి మళ్లీ ప్రయత్నించండి."

@app.route('/')
def index():
    """Render the main chat interface"""
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    """Handle chat requests"""
    try:
        data = request.get_json()
        user_message = data.get('message', '').strip()
        
        if not user_message:
            return jsonify({'reply': 'దయచేసి ఏదైనా ప్రశ్న అడగండి.'})
        
        # Categorize the message
        category = categorize_message(user_message)
        
        # Get appropriate prompt template
        prompt_template = PROMPT_TEMPLATES.get(category, PROMPT_TEMPLATES['general'])
        prompt = prompt_template.format(user_message=user_message)
        
        # Get response from Gemini
        reply = call_gemini_api(prompt)
        
        # If API fails, use fallback response
        if "లోపం" in reply or "API లోపం" in reply or "సర్వర్ ఒత్తిడి" in reply:
            import random
            fallback_responses = FALLBACK_RESPONSES.get(category, FALLBACK_RESPONSES["general"])
            fallback_reply = random.choice(fallback_responses)
            reply = f"{reply}\n\n💡 సూచన: {fallback_reply}"
        
        return jsonify({
            'reply': reply,
            'category': category,
            'timestamp': datetime.now().strftime('%H:%M')
        })
        
    except Exception as e:
        return jsonify({'reply': f'లోపం జరిగింది: {str(e)}'})

@app.route('/health')
def health():
    """Health check endpoint"""
    return jsonify({'status': 'healthy', 'message': 'Chaduvu Mitra is running!'})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000) 