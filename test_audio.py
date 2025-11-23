#!/usr/bin/env python3
"""
Audio Diagnostic Test - Identifies audio blocking issues
"""

import os
import sys
import time

print("="*70)
print("AUDIO DIAGNOSTIC TEST")
print("="*70)

# Test 1: Check if audio device exists
print("\n1. Checking Audio Device...")
print("-"*70)
try:
    import pyaudio
    p = pyaudio.PyAudio()
    device_count = p.get_device_count()
    default_output = p.get_default_output_device_info()
    
    print(f"[OK] Audio device found: {default_output['name']}")
    print(f"    Total audio devices: {device_count}")
    print(f"    Default output device: {default_output['index']}")
    
    if device_count == 0:
        print("[ERROR] No audio devices found!")
    
    p.terminate()
except ImportError:
    print("[ERROR] PyAudio not installed")
except Exception as e:
    print(f"[ERROR] Audio device check failed: {e}")

# Test 2: Check pyttsx3 TTS Engine
print("\n2. Checking Text-to-Speech Engine...")
print("-"*70)
try:
    import pyttsx3
    engine = pyttsx3.init()
    print("[OK] pyttsx3 engine initialized")
    
    # Get engine properties
    rate = engine.getProperty('rate')
    volume = engine.getProperty('volume')
    voices = engine.getProperty('voices')
    
    print(f"    Engine rate: {rate}")
    print(f"    Engine volume: {volume}")
    print(f"    Available voices: {len(voices)}")
    
    if volume == 0:
        print("[WARNING] Volume is set to 0! Increase it to hear audio")
    if rate < 50:
        print("[WARNING] Speech rate is too slow")
    
except Exception as e:
    print(f"[ERROR] TTS engine check failed: {e}")

# Test 3: Try to generate audio file
print("\n3. Testing TTS Audio Generation...")
print("-"*70)
try:
    import pyttsx3
    engine = pyttsx3.init()
    
    test_file = "test_audio.wav"
    engine.save_to_file("This is a test sound", test_file)
    engine.runAndWait()
    
    if os.path.exists(test_file):
        file_size = os.path.getsize(test_file)
        print(f"[OK] Audio file generated: {test_file}")
        print(f"    File size: {file_size} bytes")
        
        if file_size < 100:
            print("[WARNING] Audio file is very small - might be corrupted")
        else:
            print("[OK] Audio file size looks good")
    else:
        print("[ERROR] Audio file was not created")
        
except Exception as e:
    print(f"[ERROR] Audio generation failed: {e}")

# Test 4: Try to play audio with winsound
print("\n4. Testing Audio Playback with winsound...")
print("-"*70)
try:
    import winsound
    
    test_file = "test_audio.wav"
    if os.path.exists(test_file):
        print(f"[ATTEMPTING] Playing {test_file}...")
        print("    (You should hear sound in 3 seconds)")
        time.sleep(1)
        
        try:
            winsound.PlaySound(test_file, winsound.SND_FILENAME)
            print("[OK] Audio played successfully!")
        except Exception as e:
            print(f"[ERROR] Audio playback failed: {e}")
            print("    Issue: winsound cannot play audio")
            print("    Reason: Audio device might be blocked or muted")
    else:
        print("[SKIP] No audio file to test playback")
        
except ImportError:
    print("[ERROR] winsound module not available (Windows only)")
except Exception as e:
    print(f"[ERROR] Playback test failed: {e}")

# Test 5: Try system beep (simple audio test)
print("\n5. Testing System Beep (Simple Audio)...")
print("-"*70)
try:
    import winsound
    print("[ATTEMPTING] Playing system beep...")
    print("    (You should hear a short beep)")
    
    winsound.Beep(1000, 500)  # 1000Hz for 500ms
    print("[OK] System beep played!")
    
except Exception as e:
    print(f"[ERROR] System beep failed: {e}")
    print("    This means your audio device is completely blocked")

# Test 6: Clean up
print("\n6. Cleanup...")
print("-"*70)
try:
    if os.path.exists("test_audio.wav"):
        os.remove("test_audio.wav")
        print("[OK] Cleaned up test files")
except:
    pass

# Summary
print("\n" + "="*70)
print("DIAGNOSTIC SUMMARY")
print("="*70)

print("""
If you see [OK] for:
  ✓ Audio device found
  ✓ pyttsx3 engine initialized
  ✓ Audio file generated
  ✓ Audio played successfully
  → Your audio setup is WORKING!

If you see [ERROR] or [WARNING]:
  → Follow AUDIO_FIX.md guide for solutions

Common Issues:
  1. Audio device is muted (check taskbar speaker icon)
  2. Python.exe not routed to speakers (Volume Mixer)
  3. Audio device disabled (Device Manager)
  4. Audio driver issues (Update drivers)
  5. System audio is muted

Run AUDIO_FIX.md for detailed troubleshooting!
""")

print("="*70)
