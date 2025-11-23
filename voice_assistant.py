"""Basic Voice Assistant Setup (Beginner Version)
Prompts Implemented:
1. Import required libraries
2. Initialize pyttsx3 engine with moderate rate
3. Define speak(text) function
"""

import speech_recognition as sr  # For future expansion (now used in listen)
import pyttsx3
from datetime import datetime
import webbrowser
import os
from urllib.parse import quote_plus
import time
import subprocess
import glob
import requests
from dotenv import load_dotenv
import winsound
import threading
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

# Initialize the pyttsx3 engine (Prompt 2)
engine = pyttsx3.init()
# Set a moderate speaking rate (default ~200). Choose a comfortable value.
engine.setProperty("rate", 170)
# Set volume to maximum (0.0 to 1.0)
engine.setProperty("volume", 1.0)

# Optional: Select a voice (Zira is often clearer than David)
voices = engine.getProperty('voices')
if len(voices) > 1:
    engine.setProperty('voice', voices[1].id)  # Usually Zira
print("[INIT] Engine initialized with rate=170, volume=1.0")

# Load environment variables from .env file
load_dotenv()


def speak(text: str) -> None:
    """Speak the provided text using the initialized TTS engine.
    Saves to WAV file and plays it using Windows audio (non-blocking).
    Always displays text even if audio fails.

    Args:
        text: The string content to be spoken aloud.
    """
    # ALWAYS display the text response (this is the most important part)
    print("\n" + "="*60, flush=True)
    print("[RESPONSE] " + text, flush=True)
    print("="*60 + "\n", flush=True)
    
    # Try to generate and play audio in background
    try:
        # Save speech to WAV file
        temp_file = "temp_speech.wav"
        engine.save_to_file(text, temp_file)
        
        # Use runAndWait with timeout to prevent hanging
        try:
            import threading
            def run_with_timeout():
                try:
                    engine.runAndWait()
                except:
                    pass
            
            timeout_thread = threading.Thread(target=run_with_timeout, daemon=True)
            timeout_thread.start()
            timeout_thread.join(timeout=3)  # Max 3 seconds
            
        except:
            pass
        
        # Try to play the WAV file using Windows winsound (non-blocking background thread)
        if os.path.exists(temp_file):
            try:
                # Play audio in background thread so it doesn't block
                def play_audio():
                    try:
                        winsound.PlaySound(temp_file, winsound.SND_FILENAME)
                    except:
                        pass  # Silently fail - text is already displayed
                
                audio_thread = threading.Thread(target=play_audio, daemon=True)
                audio_thread.start()
                
            except:
                pass  # Audio failed, but text was already displayed
        
        # Clean up temp file immediately
        try:
            if os.path.exists(temp_file):
                os.remove(temp_file)
        except:
            pass
            
    except:
        pass  # Even if TTS fails completely, text is already displayed above


def listen(timeout: float | None = None, phrase_time_limit: float | None = None) -> str:
    """Capture audio from the default microphone and attempt speech recognition.

    Uses Google's free web speech API via SpeechRecognition. Returns recognized
    text in lowercase. Returns an empty string if speech was unintelligible or
    if a request/network error occurs.

    Args:
        timeout: Seconds to wait for phrase start (None = no timeout).
        phrase_time_limit: Maximum seconds for the phrase (None = unlimited until silence).

    Returns:
        Lowercase recognized text, or empty string on failure.
    """
    recognizer = sr.Recognizer()
    try:
        with sr.Microphone() as source:
            # Quick calibration
            import sys
            sys.stdout.flush()
            print("\n>>> CALIBRATING MICROPHONE <<<", flush=True)
            sys.stdout.flush()
            recognizer.adjust_for_ambient_noise(source, duration=1)
            
            # Set proper speech recognition parameters
            # pause_threshold: seconds of silence after speech to consider phrase complete
            # non_speaking_duration: seconds of non-speaking audio before phrase starts
            recognizer.pause_threshold = 0.5
            recognizer.non_speaking_duration = 0.3
            recognizer.phrase_threshold = 0.1
            recognizer.dynamic_energy_threshold = True
            
            # Shorter timeouts for faster feedback
            print(">>> WAITING FOR YOUR VOICE (SAY SOMETHING NOW) <<<", flush=True)
            sys.stdout.flush()
            audio = recognizer.listen(source, timeout=timeout if timeout is not None else 3, phrase_time_limit=phrase_time_limit if phrase_time_limit is not None else 5)
            
        print(">>> PROCESSING YOUR SPEECH <<<", flush=True)
        sys.stdout.flush()
        try:
            # Set language to English for faster recognition
            result = recognizer.recognize_google(audio, language='en-US')
            print(">>> RECOGNIZED: " + result.upper() + " <<<", flush=True)
            return result.lower()
        except sr.UnknownValueError:
            print(">>> FAILED: COULD NOT UNDERSTAND SPEECH <<<", flush=True)
            return ""
        except sr.RequestError as e:
            print(">>> FAILED: API ERROR <<<", flush=True)
            return ""
    except sr.exceptions.WaitTimeoutError:
        print(">>> FAILED: NO SPEECH DETECTED <<<", flush=True)
        return ""
    except (OSError, AttributeError) as e:
        # Microphone or PyAudio missing
        print(">>> FAILED: MICROPHONE ERROR <<<", flush=True)
        return ""


def find_app_on_desktop(app_name: str) -> str | None:
    """Find an app/file on the desktop by name.
    
    Args:
        app_name: Name of the app or file to find.
    
    Returns:
        Path to the app/file if found, None otherwise.
    """
    # Use proper Windows path with backslashes
    desktop_path = os.path.join(os.path.expanduser("~"), "Desktop")
    desktop_path = desktop_path.replace("/", "\\")
    
    print("[DEBUG] Desktop path: " + desktop_path)
    
    if not os.path.exists(desktop_path):
        print("[DEBUG] Desktop path does not exist")
        return None
    
    # Search for exact match or partial match
    patterns = [
        os.path.join(desktop_path, app_name + "*"),
        os.path.join(desktop_path, "*" + app_name + "*"),
    ]
    
    for pattern in patterns:
        files = glob.glob(pattern)
        if files:
            print("[DEBUG] Found matches: " + str(files))
            # Prefer .lnk (shortcuts) or .exe files
            for f in files:
                if f.endswith(('.lnk', '.exe')):
                    return f
            # Return first match if no exe/lnk found
            return files[0]
    
    print("[DEBUG] No files found matching: " + app_name)
    return None


def get_weather(city: str) -> str:
    """Get weather information for a city using wttr.in API (no auth needed).
    
    Makes GET request to wttr.in service, parses JSON response,
    and returns a spoken summary.
    
    Args:
        city: Name of the city to get weather for.
    
    Returns:
        Spoken summary string of temperature and conditions.
    """
    try:
        print("[DEBUG] Fetching weather for: " + city)
        # wttr.in API - free, no authentication needed
        url = f"https://wttr.in/{city}?format=j1"
        
        # Make GET request with timeout
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        
        # Parse JSON response
        data = response.json()
        
        # Extract weather information
        if "current_condition" in data:
            current = data["current_condition"][0]
            temp = current["temp_C"]
            condition = current["weatherDesc"][0]["value"]
            
            # Create spoken summary
            summary = f"The weather in {city} is {condition} with a temperature of {temp} degrees Celsius."
            print("[DEBUG] Weather data retrieved successfully")
            return summary
        else:
            print("[DEBUG] Unexpected API response structure")
            return f"Could not parse weather data for {city}."
    
    except requests.exceptions.ConnectionError:
        print("[DEBUG] Connection error - API unreachable")
        return f"I couldn't connect to the weather service. Please check your internet connection."
    except requests.exceptions.Timeout:
        print("[DEBUG] Request timeout")
        return "Weather service is taking too long to respond. Please try again."
    except requests.exceptions.HTTPError as e:
        print("[DEBUG] HTTP error: " + str(e))
        return f"Could not find weather data for {city}. Please try another city."
    except Exception as e:
        print("[DEBUG] Unexpected error: " + str(e))
        return "An error occurred while getting weather information."


def send_email(recipient: str, subject: str, body: str) -> bool:
    """Send an email using Gmail SMTP with TLS encryption.
    
    Retrieves sender email and password from environment variables.
    Establishes a secure TLS connection to Gmail's SMTP server and sends the message.
    
    Args:
        recipient: Email address of the recipient.
        subject: Subject line of the email.
        body: Body content of the email.
    
    Returns:
        True if email sent successfully, False otherwise.
    """
    try:
        # Get credentials from environment variables
        sender_email = os.getenv("EMAIL_ADDRESS", "")
        sender_password = os.getenv("EMAIL_PASSWORD", "")
        
        # Validate credentials
        if not sender_email or not sender_password:
            error_msg = "Email credentials not configured. Please set EMAIL_ADDRESS and EMAIL_PASSWORD in .env file."
            print("[ERROR] " + error_msg, flush=True)
            speak(error_msg)
            return False
        
        # Validate recipient email
        if not recipient or "@" not in recipient:
            error_msg = f"Invalid recipient email: {recipient}"
            print("[ERROR] " + error_msg, flush=True)
            speak(error_msg)
            return False
        
        print("[DEBUG] Preparing email for: " + recipient, flush=True)
        
        # Create email message
        message = MIMEMultipart()
        message["From"] = sender_email
        message["To"] = recipient
        message["Subject"] = subject
        
        # Attach body to email
        message.attach(MIMEText(body, "plain"))
        
        # Connect to Gmail SMTP server with TLS encryption
        print("[DEBUG] Connecting to Gmail SMTP server...", flush=True)
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()  # Enable TLS encryption
        
        # Log in with credentials
        print("[DEBUG] Logging in to email account...", flush=True)
        server.login(sender_email, sender_password)
        
        # Send email
        print("[DEBUG] Sending email...", flush=True)
        server.sendmail(sender_email, recipient, message.as_string())
        server.quit()
        
        success_msg = f"Email sent successfully to {recipient}."
        print("[SUCCESS] " + success_msg, flush=True)
        speak(success_msg)
        return True
        
    except smtplib.SMTPAuthenticationError:
        error_msg = "Authentication failed. Please check your email credentials in the .env file."
        print("[ERROR] " + error_msg, flush=True)
        speak(error_msg)
        return False
    except smtplib.SMTPException as e:
        error_msg = f"SMTP error occurred: {str(e)}"
        print("[ERROR] " + error_msg, flush=True)
        speak("Failed to send email. SMTP server error occurred.")
        return False
    except Exception as e:
        error_msg = f"Unexpected error: {str(e)}"
        print("[ERROR] " + error_msg, flush=True)
        speak("An error occurred while sending the email.")
        return False


def open_app(app_name: str) -> bool:
    """Open an application from desktop or system.
    
    Args:
        app_name: Name of the app to open.
    
    Returns:
        True if app was opened, False otherwise.
    """
    print("[DEBUG] Attempting to open app: " + app_name)
    
    # Try to find on desktop first
    app_path = find_app_on_desktop(app_name)
    if app_path:
        print("[DEBUG] Found app on desktop: " + app_path)
        try:
            os.startfile(app_path)
            return True
        except Exception as e:
            print("[DEBUG] Error opening app via startfile: " + str(e))
    
    # App specific paths for common applications
    app_specific_paths = {
        "chrome": "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe",
        "google chrome": "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe",
        "firefox": "C:\\Program Files\\Mozilla Firefox\\firefox.exe",
        "notepad": "notepad.exe",
        "calculator": "calc.exe",
        "word": "WINWORD.EXE",
        "excel": "EXCEL.EXE",
        "powershell": "powershell.exe",
        "cmd": "cmd.exe",
        "explorer": "explorer.exe",
    }
    
    app_lower = app_name.lower().strip()
    
    # Check for specific paths
    if app_lower in app_specific_paths:
        app_path = app_specific_paths[app_lower]
        print("[DEBUG] Opening app with path: " + app_path)
        try:
            if os.path.exists(app_path):
                os.startfile(app_path)
            else:
                subprocess.Popen(app_path, shell=True)
            return True
        except Exception as e:
            print("[DEBUG] Error launching app: " + str(e))
            return False
    
    # Try as system command
    print("[DEBUG] Trying to launch as system command: " + app_name)
    try:
        subprocess.Popen(app_name, shell=True)
        return True
    except Exception as e:
        print("[DEBUG] Error launching app: " + str(e))
        return False


def run_assistant(max_cycles: int | None = None) -> None:
    """Main loop of the assistant.

    Repeatedly announces it is listening, captures a command, and reacts to
    simple keywords: hello, time, search for/look up. Optionally limits cycles
    for testing via max_cycles.
    """
    print("[INIT] Starting assistant...", flush=True)
    # Skip initial speak to avoid blocking startup
    cycles = 0
    while True:
        if max_cycles is not None and cycles >= max_cycles:
            break
        cycles += 1
        print("\n" + "="*70, flush=True)
        print("CYCLE #" + str(cycles) + ": READY TO LISTEN", flush=True)
        print("="*70, flush=True)
        command = listen()
        print("="*70, flush=True)
        print("RESULT: " + repr(command), flush=True)
        print("="*70 + "\n", flush=True)
        
        if not command:
            print("[RETRY] No command heard, trying again...", flush=True)
            time.sleep(0.5)
            continue

        if "hello" in command:
            speak("Hello! How can I help you today?")
        elif "time" in command:
            current_time = datetime.now().strftime("%H:%M")
            speak(f"The current time is {current_time}.")
        elif "weather" in command:
            # Enhanced weather intent handling with clarification
            print("[DEBUG] Weather command detected", flush=True)
            city = ""
            
            # Try to extract city from command
            if "weather in" in command:
                city = command.split("weather in", 1)[1].strip()
            elif "weather for" in command:
                city = command.split("weather for", 1)[1].strip()
            elif "what is the weather" in command:
                # Prompt user to clarify the city
                speak("What city would you like to know the weather for?")
                city_response = listen()
                if city_response:
                    city = city_response
            else:
                city = command.replace("weather", "").strip()
            
            # If still no city, ask for clarification
            if not city or city.lower() in ["in", "for", ""]:
                speak("Please tell me the city name for the weather forecast. For example, say London, New York, or Paris.")
                city = listen()
            
            if city:
                print("[DEBUG] Getting weather for: " + city, flush=True)
                speak(f"Getting weather for {city}.")
                weather_info = get_weather(city)
                speak(weather_info)
            else:
                speak("I couldn't understand which city you want. Please try again.")
        elif "open" in command:
            # Extract app name after "open"
            app_name = ""
            if "open " in command:
                app_name = command.split("open ", 1)[1].strip()
            
            if app_name:
                speak(f"Opening {app_name}.")
                if open_app(app_name):
                    print("[DEBUG] App opened successfully", flush=True)
                else:
                    speak(f"I couldn't find or open {app_name}. Please check if it's on your desktop.")
            else:
                speak("Please say what app you want to open.")
        elif "search for" in command or "look up" in command:
            query = ""
            if "search for" in command:
                query = command.split("search for", 1)[1].strip()
            elif "look up" in command:
                query = command.split("look up", 1)[1].strip()
            
            if query:
                print("[DEBUG] Opening search for: " + query, flush=True)
                speak(f"Searching for {query}.")
                url = "https://www.google.com/search?q=" + quote_plus(query)
                try:
                    result = webbrowser.open(url)
                    print("[DEBUG] Browser open result: " + str(result), flush=True)
                    if not result:
                        speak("Browser may not have opened. Trying alternate method.")
                        subprocess.Popen(["start", url], shell=True)
                except Exception as e:
                    print("[DEBUG] Error opening browser: " + str(e), flush=True)
                    speak("I couldn't open the browser.")
            else:
                speak("Please say what you want to search for.")
        elif "send" in command and "email" in command or "email" in command:
            # Enhanced email intent handling with multi-step prompts
            print("[DEBUG] Email command detected", flush=True)
            
            # Check if it's "send an email" or just "email"
            if "send an email" in command or "send email" in command or "email" in command:
                speak("I'll help you send an email. Let me collect the details.")
                
                # Step 1: Get recipient email (with max 3 attempts)
                print("[DEBUG] Requesting recipient email...", flush=True)
                speak("First, please say the recipient's email address.")
                recipient = ""
                attempt = 0
                while not recipient and attempt < 3:
                    recipient = listen(timeout=5, phrase_time_limit=8)
                    attempt += 1
                    if not recipient and attempt < 3:
                        speak("I didn't catch that. Please say the email address again. For example: john at gmail dot com")
                
                if not recipient:
                    speak("Could not capture recipient email. Canceling email send.")
                    print("[ERROR] Email recipient not captured after 3 attempts", flush=True)
                else:
                    print("[DEBUG] Recipient captured: " + recipient, flush=True)
                    
                    # Step 2: Get email subject (with max 3 attempts)
                    print("[DEBUG] Requesting email subject...", flush=True)
                    speak(f"Good. Email will go to {recipient}. Now, what is the subject of the email?")
                    subject = ""
                    attempt = 0
                    while not subject and attempt < 3:
                        subject = listen(timeout=5, phrase_time_limit=8)
                        attempt += 1
                        if not subject and attempt < 3:
                            speak("I didn't catch the subject. Please say it again.")
                    
                    if not subject:
                        speak("Could not capture subject. Canceling email send.")
                        print("[ERROR] Email subject not captured after 3 attempts", flush=True)
                    else:
                        print("[DEBUG] Subject captured: " + subject, flush=True)
                        
                        # Step 3: Get email body (with max 3 attempts)
                        print("[DEBUG] Requesting email body...", flush=True)
                        speak(f"The subject is: {subject}. Now please say the message or body of the email.")
                        body = ""
                        attempt = 0
                        while not body and attempt < 3:
                            body = listen(timeout=5, phrase_time_limit=8)
                            attempt += 1
                            if not body and attempt < 3:
                                speak("I didn't catch the message. Please say the email body again.")
                        
                        if not body:
                            speak("Could not capture message. Canceling email send.")
                            print("[ERROR] Email body not captured after 3 attempts", flush=True)
                        else:
                            print("[DEBUG] Body captured: " + body, flush=True)
                            
                            # Step 4: Confirm and send
                            speak(f"Sending email to {recipient} with subject {subject}. Please wait...")
                            send_email(recipient, subject, body)
        elif "quit" in command or "exit" in command:
            speak("Goodbye.")
            break
        else:
            speak("Command not recognized. Try hello, time, weather, open an app, search for something, or send email.")

        # Small pause to reduce CPU usage
        time.sleep(0.2)


if __name__ == "__main__":
    # Allow limiting cycles for testing via env var ASSISTANT_MAX_CYCLES
    max_cycles_value = os.getenv("ASSISTANT_MAX_CYCLES")
    max_cycles = None
    if max_cycles_value and max_cycles_value.isdigit():
        max_cycles = int(max_cycles_value)
    run_assistant(max_cycles=max_cycles)
