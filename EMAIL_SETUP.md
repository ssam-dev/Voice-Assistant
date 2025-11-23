# Email Setup Guide for Voice Assistant

## Current Status
❌ Email credentials are NOT configured (using placeholders)

## To Enable Email Sending, Follow These Steps:

### Step 1: Enable 2-Factor Authentication on Gmail
1. Go to https://myaccount.google.com/security
2. Look for "2-Step Verification" 
3. Click "Enable 2-Step Verification"
4. Follow Google's instructions to set up (you'll need your phone)
5. Confirm it's enabled

### Step 2: Generate App Password
1. Go to https://myaccount.google.com/apppasswords
   (You MUST have 2-Factor Authentication enabled, or this page won't appear)
2. Select "Mail" and "Windows Computer" from the dropdowns
3. Click "Generate"
4. Google will show you a 16-character password
5. Copy this password

### Step 3: Update .env File
1. Open `.env` file in the voice assistant folder
2. Replace these lines:
   ```
   EMAIL_ADDRESS=your_email@gmail.com
   EMAIL_PASSWORD=your_app_password_here
   ```
   With:
   ```
   EMAIL_ADDRESS=your_actual_gmail@gmail.com
   EMAIL_PASSWORD=xxxx xxxx xxxx xxxx
   ```
   (Replace with your real Gmail and the 16-char App Password)

### Step 4: Test the Configuration
Run: `.\.venv\Scripts\python.exe test_email.py`

Expected output should show:
```
[OK] Connected to SMTP server
[OK] TLS encryption enabled
[OK] Authentication successful!
[SUCCESS] Email functionality is working correctly!
```

### Step 5: Use Email in Voice Assistant
Once configured, say:
- **"send email"** or **"email"**
- Follow voice prompts for recipient, subject, and message
- Assistant will send securely via Gmail

## Security Notes
- App Password is safer than using your real Gmail password
- Each app gets its own unique password
- You can delete any app password from Google Account settings
- This password is only used by your voice assistant

## Troubleshooting

**Problem: "Authentication failed"**
- Check: Is 2-Factor Authentication enabled?
- Check: Did you generate an App Password (not using regular Gmail password)?
- Check: Is the email and password correctly copied to .env?

**Problem: "Connection refused"**
- Check your internet connection
- Gmail SMTP may be blocked by firewall (unlikely)

**Problem: Email doesn't send**
- Check debug output for error messages
- Verify recipient email address is valid
- Make sure App Password was copied correctly (with spaces removed if needed)

## More Help
- Gmail App Passwords: https://support.google.com/accounts/answer/185833
- Gmail Security: https://myaccount.google.com/security
