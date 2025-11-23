# Voice Assistant 🎤

A Python-based intelligent voice assistant that listens to commands, processes them, and responds with text and audio.

## Features ✨

- 🎤 **Speech Recognition** - Understand voice commands in real-time
- 🔊 **Text-to-Speech** - Responds with synthesized voice
- 🌤️ **Weather** - Get weather for any city
- 📧 **Email** - Send emails via Gmail securely
- 🌐 **Web Search** - Search Google instantly
- 🚀 **App Launcher** - Open desktop/system applications
- ⏰ **Time Telling** - Current time on demand
- 💬 **Smart Prompts** - Clarification for complex commands

## Quick Start 🚀

### Prerequisites
- **Python 3.10+** - [Download here](https://www.python.org/downloads/)
- **Microphone** - For voice input
- **Internet Connection** - For speech and APIs
- **Windows 7+, Linux, or macOS**

### Installation (5 minutes)

```powershell
# 1. Navigate to project
cd "C:\Users\samar\OneDrive\Desktop\oasis intership\voice assistant"

# 2. Create virtual environment
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the assistant
.\.venv\Scripts\python.exe voice_assistant.py

# Or simply use the launcher
run.bat
```

## Available Commands 📝

| Command | Example | Response |
|---------|---------|----------|
| **hello** | "hello" | Friendly greeting |
| **time** | "what time is it" | Current time |
| **weather** | "weather in london" | Weather information |
| **open app** | "open calculator" | Launches application |
| **search** | "search for python" | Google search |
| **send email** | "send email" | Multi-step email sending |
| **exit** | "exit" or "quit" | Closes assistant |

### Supported Apps
- Chrome, Firefox
- Notepad, Calculator
- Word, Excel
- PowerShell, CMD, Explorer
- Any app on Desktop or system PATH

## Configuration 🔧

### Email Setup (Optional)

To enable email sending:

1. **Enable Gmail 2-Factor Authentication:**
   - Go to https://myaccount.google.com/security
   - Enable "2-Step Verification"

2. **Generate App Password:**
   - Go to https://myaccount.google.com/apppasswords
   - Select: Mail + Windows Computer
   - Copy the 16-character password

3. **Update .env file:**
```
EMAIL_ADDRESS=your_email@gmail.com
EMAIL_PASSWORD=xxxx xxxx xxxx xxxx
```

4. **Test email:**
```powershell
.\.venv\Scripts\python.exe test_email.py
```

See `EMAIL_SETUP.md` for detailed instructions.

## Troubleshooting 🔧

### Microphone not detected
```powershell
.\.venv\Scripts\python.exe test_audio.py
```

### Speech not recognized
- Speak clearly and wait for the prompt
- Check internet connection
- Reduce background noise

### Email not sending
```powershell
.\.venv\Scripts\python.exe test_email.py
```
See `EMAIL_SETUP.md` for email configuration.

### Audio output blocked
- Response text will display even if audio is blocked
- Check Windows volume settings
- Verify speakers are connected

**Full troubleshooting guides available:**
- `EMAIL_SETUP.md` - Email configuration
- `ENABLE_2FA_GUIDE.md` - Gmail 2FA setup
- `AUDIO_FIX.md` - Audio troubleshooting
- `DEPLOYMENT_GUIDE.md` - Full deployment instructions

## Project Structure 📁

```
voice-assistant/
├── voice_assistant.py          # Main application
├── .env                         # Configuration (edit this)
├── .venv/                       # Virtual environment
├── requirements.txt             # Dependencies
├── run.bat                      # Windows launcher
├── run.sh                       # Linux/Mac launcher
├── test_email.py               # Email test script
├── test_audio.py               # Audio test script
└── Documentation/
    ├── README.md               # This file
    ├── DEPLOYMENT_GUIDE.md     # Deployment steps
    ├── EMAIL_SETUP.md          # Email configuration
    ├── ENABLE_2FA_GUIDE.md     # Gmail 2FA
    └── AUDIO_FIX.md            # Audio help
```

## Technology Stack 🛠️

- **Speech Recognition:** Google Speech API (free, cloud-based)
- **Text-to-Speech:** pyttsx3 (offline, local)
- **Weather:** wttr.in API (free, no authentication)
- **Email:** Gmail SMTP with TLS encryption
- **Framework:** Python 3.10+

## System Requirements 📋

| Aspect | Minimum | Recommended |
|--------|---------|-------------|
| OS | Windows 7, Ubuntu 18, macOS 10.12 | Windows 10+, Ubuntu 20+, macOS 12+ |
| Python | 3.10 | 3.11+ |
| RAM | 512MB | 2GB |
| Disk | 300MB | 500MB |
| Internet | Required | Required |

## Usage Example 💬

```
[INIT] Engine initialized with rate=170, volume=1.0
[INIT] Starting assistant...

======================================================================
CYCLE #1: READY TO LISTEN
======================================================================

>>> CALIBRATING MICROPHONE <<<
>>> WAITING FOR YOUR VOICE (SAY SOMETHING NOW) <<<

You: "hello"

>>> PROCESSING YOUR SPEECH <<<
>>> RECOGNIZED: HELLO <<<

======================================================================
[RESPONSE] Hello! How can I help you today?
======================================================================
```

## Advanced Features 🔬

### Run with Limited Cycles (Testing)
```powershell
$env:ASSISTANT_MAX_CYCLES=3
.\.venv\Scripts\python.exe voice_assistant.py
```

### Environment Variables
- `ASSISTANT_MAX_CYCLES` - Limit listening loops for testing
- `EMAIL_ADDRESS` - Gmail address for email sending
- `EMAIL_PASSWORD` - Gmail App Password (not regular password)

### Customize Commands

Edit `voice_assistant.py` in the `run_assistant()` function:

```python
elif "your_command" in command:
    speak("Your response")
    # Add your custom code here
```

## Performance Tips ⚡

- First request: 2-3 seconds (API warmup)
- Subsequent requests: < 1 second
- Speak clearly for better recognition
- Use short, specific commands
- Stable internet improves accuracy

## Known Limitations ⚠️

- Requires internet (Google Speech API)
- English language only (currently)
- Command patterns are pattern-matched (not AI/NLP)
- Audio playback depends on system TTS quality

## Deployment 🚀

To deploy on another machine, see `DEPLOYMENT_GUIDE.md` for:
- Cloud deployment (AWS, Google Cloud, Azure)
- Standalone executable creation
- Windows Scheduler automation
- Docker containerization

## Version Info 📜

**v1.0 - Complete**
- ✅ Speech Recognition
- ✅ Text-to-Speech
- ✅ Weather API
- ✅ Email (Gmail)
- ✅ Web Search
- ✅ App Launcher
- ✅ Time Telling
- ✅ Smart Prompts

## Getting Help 💬

1. Check relevant `.md` file for your issue
2. Run test scripts (test_email.py, test_audio.py)
3. Review console output (look for [DEBUG] and [ERROR] messages)
4. Verify `.env` configuration

## License 📄

Educational project - Use freely.

---

**Ready to start?** Run `run.bat` (Windows) or `run.sh` (Linux/Mac) and say "hello"! 🎤🚀
