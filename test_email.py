#!/usr/bin/env python3
"""
Test script to verify email sending functionality
"""

import os
import sys
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Get email credentials
sender_email = os.getenv("EMAIL_ADDRESS", "")
sender_password = os.getenv("EMAIL_PASSWORD", "")

print("="*70)
print("EMAIL CONFIGURATION TEST")
print("="*70)

print("\n1. Checking Email Credentials...")
print("-" * 70)

if not sender_email or sender_email == "your_email@gmail.com":
    print("[ERROR] EMAIL_ADDRESS not configured or using placeholder")
    print("        Current value: " + sender_email)
    print("\n[ACTION REQUIRED]")
    print("1. Go to https://myaccount.google.com/apppasswords")
    print("2. Enable 2-Factor Authentication first (if not already enabled)")
    print("3. Generate an App Password for Gmail")
    print("4. Update .env file with:")
    print("   EMAIL_ADDRESS=your_real_email@gmail.com")
    print("   EMAIL_PASSWORD=your_16_character_app_password")
else:
    print("[OK] EMAIL_ADDRESS configured: " + sender_email)

if not sender_password or sender_password == "your_app_password_here":
    print("[ERROR] EMAIL_PASSWORD not configured or using placeholder")
    print("        Current value: " + sender_password)
else:
    print("[OK] EMAIL_PASSWORD configured: " + ("*" * len(sender_password)))

print("\n2. Testing SMTP Connection...")
print("-" * 70)

try:
    import smtplib
    print("[ATTEMPTING] Connecting to Gmail SMTP server (smtp.gmail.com:587)...")
    server = smtplib.SMTP("smtp.gmail.com", 587)
    print("[OK] Connected to SMTP server")
    
    print("[ATTEMPTING] Starting TLS encryption...")
    server.starttls()
    print("[OK] TLS encryption enabled")
    
    print("[ATTEMPTING] Logging in with credentials...")
    server.login(sender_email, sender_password)
    print("[OK] Authentication successful!")
    
    server.quit()
    print("\n[SUCCESS] Email functionality is working correctly!")
    print("\nYou can now use the email feature in voice assistant:")
    print("- Say 'send email' or 'email'")
    print("- Follow the voice prompts to enter recipient, subject, and body")
    
except smtplib.SMTPAuthenticationError:
    print("[ERROR] Authentication failed!")
    print("        Possible causes:")
    print("        1. Wrong email address or app password")
    print("        2. 2-Factor Authentication not enabled on Gmail account")
    print("        3. App Password not generated correctly")
    print("\n        Fix: Follow the instructions above")
    
except smtplib.SMTPException as e:
    print(f"[ERROR] SMTP error: {str(e)}")
    print("        Check your internet connection and Gmail SMTP settings")
    
except Exception as e:
    print(f"[ERROR] Unexpected error: {str(e)}")
    print("        Make sure your credentials are correct in .env file")

print("\n" + "="*70)
