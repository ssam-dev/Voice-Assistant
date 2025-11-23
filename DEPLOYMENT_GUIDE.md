# Voice Assistant - Deployment Guide

## Project Overview
A Python-based voice assistant that listens to voice commands, processes them, and responds with text/audio.

**Key Features:**
- ✅ Speech Recognition (Google Speech API)
- ✅ Text-to-Speech (pyttsx3)
- ✅ Weather Lookup (wttr.in API)
- ✅ Email Sending (Gmail SMTP)
- ✅ Web Search (Google Search)
- ✅ App Launching (Desktop/System apps)
- ✅ Time Telling

---

## Deployment Options

### Option 1: Deploy as Python Project (Recommended)
**Best for:** Developers, Linux/Mac users, customization

**Requirements:**
- Python 3.10 or higher
- Windows (for audio features), Linux/Mac (text only)

**Steps:**
1. Copy entire project folder
2. Install Python 3.10+
3. Create virtual environment
4. Install dependencies
5. Configure .env file
6. Run voice_assistant.py

---

### Option 2: Deploy as Standalone Executable (Windows Only)
**Best for:** End users, no Python installation needed

**Create executable using PyInstaller:**
```powershell
pip install pyinstaller
pyinstaller --onefile --windowed voice_assistant.py
```

**Output:** `dist/voice_assistant.exe`

---

### Option 3: Deploy to Cloud/Server
**Best for:** Running 24/7, integration with other services

**Options:**
- AWS Lambda (voice input via API)
- Google Cloud Run (REST API)
- Azure Bot Service
- Local server with REST API

---

## Detailed Deployment Steps

### Step 1: Prepare the Project

```powershell
# Copy project to deployment location
Copy-Item -Path "C:\Users\samar\OneDrive\Desktop\oasis intership\voice assistant" `
          -Destination "C:\Program Files\VoiceAssistant" -Recurse

# Or use Git
git clone <your-repo-url> voice-assistant
cd voice-assistant
```

### Step 2: Install Python
- Download Python 3.10+ from https://www.python.org/downloads/
- ✅ Check "Add Python to PATH" during installation
- Verify: `python --version`

### Step 3: Create Virtual Environment

```powershell
# Navigate to project
cd "C:\Program Files\VoiceAssistant"

# Create virtual environment
python -m venv .venv

# Activate it
.\.venv\Scripts\Activate.ps1
```

### Step 4: Install Dependencies

```powershell
pip install -r requirements.txt

# Verify installation
pip list
```

### Step 5: Configure Environment Variables

Edit `.env` file:
```
# Weather API (optional, currently using free API)
OPENWEATHER_API_KEY=your_key_here

# Gmail SMTP for Email
EMAIL_ADDRESS=your_email@gmail.com
EMAIL_PASSWORD=your_app_password_here
```

**For Email Setup:**
1. Enable 2-Factor Authentication: https://myaccount.google.com/security
2. Generate App Password: https://myaccount.google.com/apppasswords
3. Update .env with credentials
4. Test: `.\.venv\Scripts\python.exe test_email.py`

### Step 6: Test the Installation

```powershell
# Test with 2 cycles
$env:ASSISTANT_MAX_CYCLES=2
.\.venv\Scripts\python.exe voice_assistant.py

# Try commands:
# - "hello"
# - "what time is it"
# - "weather in london"
# - "open calculator"
# - "search for python"
# - "send email"
```

### Step 7: Create Startup Script

**Windows Batch File (run.bat):**
```batch
@echo off
cd /d "%~dp0"
call .venv\Scripts\activate.bat
python voice_assistant.py
pause
```

**Windows PowerShell (run.ps1):**
```powershell
cd $PSScriptRoot
.\.venv\Scripts\Activate.ps1
python voice_assistant.py
```

**Linux/Mac (run.sh):**
```bash
#!/bin/bash
cd "$(dirname "$0")"
source .venv/bin/activate
python voice_assistant.py
```

### Step 8: Optional - Create Windows Scheduler Task

**To run automatically on startup:**
```powershell
# Create task
$action = New-ScheduledTaskAction -Execute "C:\Program Files\VoiceAssistant\run.bat"
$trigger = New-ScheduledTaskTrigger -AtStartup
Register-ScheduledTask -Action $action -Trigger $trigger -TaskName "VoiceAssistant" -Description "Voice Assistant Startup"

# Remove task
Unregister-ScheduledTask -TaskName "VoiceAssistant"
```

---

## Troubleshooting Deployment

### Problem: "Python not found"
**Solution:** Add Python to PATH or use full path:
```powershell
"C:\Program Files\Python313\python.exe" voice_assistant.py
```

### Problem: "ModuleNotFoundError"
**Solution:** Install dependencies:
```powershell
pip install -r requirements.txt
```

### Problem: "Microphone not found"
**Solution:** 
- Check PyAudio installation: `python -c "import pyaudio"`
- On Windows: May need VC++ Build Tools
- Alternative: Run text-only mode (responses still visible)

### Problem: "Speech recognition not working"
**Solution:**
- Check internet connection (Google Speech API needs it)
- Test: `python -c "import speech_recognition; print('OK')"`

### Problem: "Email not sending"
**Solution:**
- Verify 2FA is enabled on Gmail
- Verify App Password is generated correctly
- Test: `.\.venv\Scripts\python.exe test_email.py`
- Check .env file formatting (no extra spaces/quotes)

---

## System Requirements

**Minimum:**
- OS: Windows 7+, Linux, macOS
- Python: 3.10+
- RAM: 512MB
- Disk: 500MB (with dependencies)
- Internet: Required (Google APIs)

**Recommended:**
- OS: Windows 10+, Ubuntu 20+
- Python: 3.11+
- RAM: 2GB
- Disk: 1GB
- Microphone: USB or built-in
- Speaker: For audio output

**For Audio:**
- Windows: Native audio support
- Linux: ALSA or PulseAudio
- Mac: CoreAudio

---

## Project Structure

```
voice-assistant/
├── voice_assistant.py          # Main application
├── .env                         # Configuration (Git ignored)
├── .venv/                       # Virtual environment
├── requirements.txt             # Python dependencies
├── README.md                    # User guide
├── EMAIL_SETUP.md              # Email configuration guide
├── ENABLE_2FA_GUIDE.md         # Gmail 2FA setup
├── AUDIO_FIX.md                # Audio troubleshooting
├── test_email.py               # Email test script
└── test_audio.py               # Audio test script
```

---

## Production Deployment Checklist

- [ ] Python 3.10+ installed
- [ ] Virtual environment created and activated
- [ ] Dependencies installed (requirements.txt)
- [ ] .env file configured with real credentials
- [ ] Email credentials tested (test_email.py)
- [ ] Audio tested on target machine
- [ ] Speech recognition tested with microphone
- [ ] All commands tested (hello, weather, email, etc.)
- [ ] Startup script created
- [ ] Documentation copied to deployment location
- [ ] User has access to microphone and speaker
- [ ] Internet connection verified

---

## Usage After Deployment

### Run the Assistant

```powershell
# PowerShell
.\.venv\Scripts\python.exe voice_assistant.py

# Command Prompt
.venv\Scripts\python.exe voice_assistant.py

# Or use run.bat if created
run.bat
```

### Available Commands

| Command | Example | Result |
|---------|---------|--------|
| Hello | "hello" | Greeting response |
| Time | "what time is it" | Current time |
| Weather | "weather in london" | Weather info |
| Open app | "open calculator" | Launches calculator |
| Search | "search for python" | Google search |
| Email | "send email" | Multi-step email send |
| Exit | "exit" or "quit" | Exit assistant |

### Command Tips

- Speak clearly and wait for ">>> WAITING FOR YOUR VOICE" prompt
- Pause between words for better recognition
- Use "at" instead of "@" (say "john at gmail dot com")
- Say city names clearly for weather ("london", "new york")

---

## Support & Updates

**For issues:**
1. Check troubleshooting guides (EMAIL_SETUP.md, AUDIO_FIX.md)
2. Run test scripts (test_email.py, test_audio.py)
3. Check debug output (messages show [DEBUG] and [ERROR] info)

**To update:**
```powershell
cd project-folder
git pull origin main
pip install -r requirements.txt --upgrade
```

---

## File Descriptions

- **voice_assistant.py** - Main application (run this!)
- **requirements.txt** - All Python package dependencies
- **.env** - Configuration file (API keys, credentials)
- **test_email.py** - Test email functionality
- **test_audio.py** - Test audio output
- **README.md** - User guide
- **EMAIL_SETUP.md** - Gmail configuration
- **ENABLE_2FA_GUIDE.md** - 2FA setup steps
- **AUDIO_FIX.md** - Audio troubleshooting

---

## Deployment Complete!

Your voice assistant is now ready to use. Simply run:

```powershell
.\.venv\Scripts\python.exe voice_assistant.py
```

Say "hello" to get started! 🎤🔊
