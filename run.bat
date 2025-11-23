@echo off
REM Voice Assistant Startup Script for Windows
REM This script activates the virtual environment and runs the voice assistant

cd /d "%~dp0"

REM Check if virtual environment exists
if not exist ".venv" (
    echo ERROR: Virtual environment not found!
    echo Please run: python -m venv .venv
    pause
    exit /b 1
)

REM Activate virtual environment
call .venv\Scripts\activate.bat

REM Check if dependencies are installed
python -c "import speech_recognition" >nul 2>&1
if errorlevel 1 (
    echo Installing dependencies...
    pip install -r requirements.txt
)

REM Run the voice assistant
echo.
echo ======================================================================
echo Starting Voice Assistant...
echo ======================================================================
echo.
python voice_assistant.py

pause
