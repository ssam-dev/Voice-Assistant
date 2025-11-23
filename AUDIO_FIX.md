# Audio Blocked - Complete Fix Guide

## Quick Fixes (Try These First)

### Fix 1: Check Volume Mixer
1. Click the **Speaker icon** in bottom-right taskbar
2. Make sure volume is **NOT muted** (there should be NO red X)
3. Drag the slider to **50-100%**
4. If it still says "Muted", click it to unmute

### Fix 2: Route Audio to Python
1. Right-click the **Speaker icon** in taskbar
2. Click **"Open Volume mixer"** or **"App volume and device preferences"**
3. Scroll down and find **"python.exe"** or **"voice_assistant"**
4. Click the dropdown under "Output" 
5. Select your speakers/headphones (NOT "No device" or "Muted")
6. Close the window

### Fix 3: Test System Audio First
1. Open **YouTube** or any website with sound
2. Try to play a video - **Can you hear it?**
   - **YES** → Go to Fix 4
   - **NO** → Your system audio is muted (fix system audio first)

### Fix 4: Check Device Manager
1. Press **Windows key + X**
2. Click **"Device Manager"**
3. Expand **"Sound, video and game controllers"**
4. Look for your audio device (e.g., "Realtek", "Intel Audio", etc.)
5. **NO RED X** on the device? Good!
6. **HAS RED X?** → Right-click → Select **"Enable device"**

### Fix 5: Restart Audio Service
1. Press **Windows key + R**
2. Type: `services.msc`
3. Press Enter
4. Find **"Windows Audio"**
5. Right-click → Click **"Restart"**
6. Close the window

---

## Step-by-Step Windows Settings Fix

### For Windows 10:
1. Click **Start Menu**
2. Type **"Sound settings"**
3. Click **"Sound settings"** in results
4. Under "Output":
   - Make sure **volume is NOT 0**
   - Make sure there's a speaker selected (not "No device")
5. Scroll down to "Volume mixer"
6. Expand "App volume and device preferences"
7. Find "python.exe" and set output to your speaker

### For Windows 11:
1. Click **Start Menu**
2. Type **"Volume mixer"**
3. Click **"Volume mixer"**
4. Under "App volume and device":
   - Find **"python.exe"** or **"python3.exe"**
   - Click it
   - Set "Output device" to your speakers/headphones
   - Close

---

## Diagnose the Problem

Run this test script to identify the exact issue:

```powershell
.\.venv\Scripts\python.exe test_audio.py
```

This will:
1. Check if audio device is available
2. Test TTS engine
3. Try to play a test sound
4. Tell you exactly what's wrong

---

## Nuclear Option (Last Resort)

If nothing works:

### 1. Update Audio Drivers
1. Right-click **Start Menu**
2. Click **"Device Manager"**
3. Expand **"Sound, video and game controllers"**
4. Right-click your audio device
5. Click **"Update driver"**
6. Choose **"Search automatically for updated driver software"**
7. Restart your computer

### 2. Reinstall Audio Drivers
1. Go to your **computer manufacturer's website** (Dell, HP, Lenovo, etc.)
2. Download the latest **audio driver** for your model
3. Install it
4. Restart

### 3. Check BIOS Settings (Advanced)
- On startup, press **Delete** or **F2** (varies by computer)
- Find **Integrated Audio** or **Onboard Audio**
- Make sure it's **"Enabled"**
- Save and restart

---

## What NOT to Do

❌ Don't mute Discord or other apps' audio  
❌ Don't set Python to "Muted" in Volume Mixer  
❌ Don't uninstall your audio driver  
❌ Don't mess with BIOS unless you know what you're doing  

---

## Test Commands

### Test 1: Check if sound works at all
```powershell
# Open PowerShell as Administrator
# Then run:
[System.media.soundplayer]"C:\Windows\Media\tada.wav").PlaySync()
```

If you hear "tada" sound → Your system audio works, issue is with Python

If no sound → Your system audio is blocked

### Test 2: Run voice assistant with debug
```powershell
cd "C:\Users\samar\OneDrive\Desktop\oasis intership\voice assistant"
.\.venv\Scripts\python.exe voice_assistant.py
```

Look at console output:
- `[SPEAKING NOW]` appears → TTS is working, audio just not heard
- No output → TTS is failing

---

## Common Issues & Fixes

| Issue | Solution |
|-------|----------|
| Python not in Volume Mixer | Restart voice assistant, then check again |
| Output device shows "No device" | Change it to your speaker/headphone |
| Audio device has red X in Device Manager | Right-click → Enable device |
| Everything looks fine but no sound | Update audio driver |
| Taskbar speaker icon has red X | Your system is muted |

---

## Still Not Working?

Try this diagnostic:

1. Open **Command Prompt**
2. Run: `tasklist \| findstr audio`
3. Tell me what services are running

Or check if Python can even access audio:

```powershell
.\.venv\Scripts\python.exe -c "import winsound; winsound.Beep(1000, 500)"
```

If you hear a beep → Audio works, issue is with TTS settings  
If no beep → Audio device access is blocked

---

## Contact Help

If still stuck:
1. Take a screenshot of Volume mixer app
2. Take a screenshot of Device Manager
3. Tell me exactly:
   - What Windows version (10 or 11)?
   - Do you hear sound from YouTube?
   - What happens when you run the voice assistant?
