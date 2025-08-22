# 🚀 Quick Setup Guide - Chaduvu Mitra

## ⚡ Quick Start (5 minutes)

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Add Your Gemini API Key
**Option A: Direct in app.py**
```python
# In app.py, line 10, replace:
GEMINI_API_KEY = "YOUR_ACTUAL_API_KEY_HERE"
```

**Option B: Environment Variable**
```bash
export GEMINI_API_KEY="your_api_key_here"
```

### 3. Run the Application
```bash
python app.py
```

### 4. Open in Browser
```
http://localhost:5000
```

## 🔑 Getting Gemini API Key

1. Visit [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Sign in with your Google account
3. Click "Create API Key"
4. Copy the key and add it to your configuration

## 🧪 Test the Application

Run the test script to verify everything works:
```bash
python test_app.py
```

## 📱 Features Ready to Use

✅ **ChatGPT-style Interface** - Clean, modern chat UI  
✅ **Telugu Language Support** - Full Telugu input/output  
✅ **Quick Action Buttons** - Pre-defined common questions  
✅ **Subject Categories** - Math, Science, Social Studies  
✅ **Career Guidance** - Personalized advice  
✅ **Motivational Support** - Emotional encouragement  
✅ **Exam Preparation** - Study tips and strategies  
✅ **Mobile Responsive** - Works on all devices  

## 🎯 Sample Questions to Try

### Academic Help
- "గణితంలో బీజగణితం ఎలా చదవాలి?"
- "ఫోటోసింథసిస్ అంటే ఏమిటి?"
- "భారత స్వాతంత్ర్య ఉద్యమం గురించి చెప్పు"

### Career Guidance
- "నాకు కంప్యూటర్స్ అంటే ఇష్టం, ఏమవ్వాలి?"
- "డాక్టర్ అవ్వాలంటే ఏమి చేయాలి?"

### Motivation
- "నాకు చదవాలని అనిపించడం లేదు"
- "పరీక్షలకు భయపడుతున్నాను"

## 🚀 Deployment

### Local Development
```bash
python app.py
```

### Production (Render/Railway/Heroku)
1. Push to your repository
2. Set environment variable: `GEMINI_API_KEY`
3. Deploy!

## 🛠️ Troubleshooting

**"API Key Error"**
- Verify your Gemini API key is correct
- Check if the key has proper permissions

**"Port Already in Use"**
- Change port in app.py or kill existing process
- Try: `python app.py --port 5001`

**"Import Errors"**
- Run: `pip install -r requirements.txt`

## 📞 Need Help?

1. Check the full [README.md](README.md)
2. Run `python test_app.py` for diagnostics
3. Verify your API key is working

---

**🎉 You're all set! Start helping Telugu-speaking students today!** 