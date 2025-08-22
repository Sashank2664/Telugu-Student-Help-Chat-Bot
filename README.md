# 📚 చదువు మిత్రుడు (Chaduvu Mitra)

**AI Assistant for Telugu-speaking Students**

A web-based AI assistant designed to support Telugu-speaking students with academic help, career guidance, exam preparation, and emotional support - all in Telugu language.

## 🌟 Features

### 🎓 Academic Support
- **Mathematics Help**: Step-by-step solutions and explanations
- **Science Assistance**: Physics, Chemistry, Biology concepts
- **Social Studies**: History, Geography, Civics support
- **Exam Preparation**: Study tips, time management, stress relief

### 💼 Career Guidance
- Personalized career advice based on interests
- Information about various career paths
- Educational requirements and opportunities

### 💪 Emotional Support
- Motivational messages and encouragement
- Stress management techniques
- Confidence building support

### 🎨 User Experience
- **ChatGPT-style Interface**: Clean, modern chat UI
- **Telugu Language Support**: Full Telugu input/output
- **Quick Action Buttons**: Pre-defined common questions
- **Mobile Responsive**: Works on all devices
- **Real-time Chat**: Instant responses with typing indicators

## 🚀 Quick Start

### Prerequisites
- Python 3.7 or higher
- Google Gemini API key

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd ChaduvuMitra
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up Gemini API Key**
   
   **Option 1: Environment Variable**
   ```bash
   export GEMINI_API_KEY="your_api_key_here"
   ```
   
   **Option 2: Direct in app.py**
   ```python
   GEMINI_API_KEY = "your_api_key_here"  # Replace in app.py line 10
   ```

4. **Run the application**
   ```bash
   python app.py
   ```

5. **Open your browser**
   ```
   http://localhost:5000
   ```

## 🔧 Configuration

### API Key Setup
1. Visit [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Create a new API key
3. Add it to your environment or directly in `app.py`

### Customization
- **Prompts**: Modify `PROMPT_TEMPLATES` in `app.py` for different response styles
- **Categories**: Add new categories in `categorize_message()` function
- **UI**: Customize colors and styling in `templates/index.html`

## 📱 Usage Examples

### Academic Questions
```
User: "గణితంలో బీజగణితం ఎలా చదవాలి?"
Bot: "బీజగణితం చదవడానికి కొన్ని ముఖ్యమైన చిట్కాలు..."

User: "ఫోటోసింథసిస్ అంటే ఏమిటి?"
Bot: "ఫోటోసింథసిస్ అనేది మొక్కలు సూర్యరశ్మిని ఉపయోగించి..."
```

### Career Guidance
```
User: "నాకు బయాలజీ అంటే ఇష్టం, నేను ఏమవ్వచ్చు?"
Bot: "బయాలజీలో ఆసక్తి ఉన్న మీకు ఈ వృత్తులు సరైనవి..."
```

### Motivation
```
User: "నాకు చదవాలని అనిపించడం లేదు"
Bot: "అలాంటి భావనలు అందరికీ వస్తాయి. కానీ మీరు చాలా బలమైనవారు..."
```

## 🏗️ Architecture

```
Frontend (HTML/CSS/JS)
    ↓
Flask Server (Python)
    ↓
Gemini API (Google AI)
    ↓
Response Processing
    ↓
Telugu Output
```

### File Structure
```
ChaduvuMitra/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── README.md             # This file
├── templates/
│   └── index.html        # Chat interface
└── .env                  # Environment variables (optional)
```

## 🎯 Prompt Categories

The application automatically categorizes user messages and uses specialized prompts:

1. **Math** (`గణితం`, `math`, `లెక్క`)
2. **Science** (`సైన్స్`, `science`, `భౌతిక శాస్త్రం`)
3. **Social Studies** (`సామాజిక శాస్త్రం`, `social`, `చరిత్ర`)
4. **Career** (`వృత్తి`, `career`, `జాబ్`)
5. **Motivation** (`ప్రేరణ`, `motivation`, `భయం`)
6. **Exam Tips** (`పరీక్ష`, `exam`, `సిద్ధత`)
7. **General** (default for other queries)

## 🚀 Deployment

### Local Development
```bash
python app.py
```

### Production (Render/Railway/Heroku)
1. Create `Procfile`:
   ```
   web: gunicorn app:app
   ```

2. Set environment variables:
   ```
   GEMINI_API_KEY=your_api_key_here
   ```

3. Deploy to your preferred platform

## 🔒 Security Notes

- Never commit your API key to version control
- Use environment variables for sensitive data
- Consider rate limiting for production use

## 🛠️ Troubleshooting

### Common Issues

1. **API Key Error**
   ```
   Solution: Verify your Gemini API key is correct and has proper permissions
   ```

2. **Import Errors**
   ```
   Solution: Run `pip install -r requirements.txt`
   ```

3. **Port Already in Use**
   ```
   Solution: Change port in app.py or kill existing process
   ```

## 📈 Future Enhancements

- [ ] Voice input/output support
- [ ] User accounts and progress tracking
- [ ] Telegram/WhatsApp integration
- [ ] Admin dashboard for prompt management
- [ ] Multi-language support
- [ ] Offline mode with local models

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- Google Gemini API for AI capabilities
- Flask framework for web development
- Telugu language community for inspiration

## 📞 Support

For support or questions:
- Create an issue in the repository
- Contact: [Your Contact Information]

---

**Made with ❤️ for Telugu-speaking students**

*చదువు మిత్రుడు - మీ చదువు సహాయకుడు* 