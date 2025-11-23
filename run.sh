#!/bin/bash
# Voice Assistant Startup Script for Linux/macOS
# This script activates the virtual environment and runs the voice assistant

cd "$(dirname "$0")"

# Check if virtual environment exists
if [ ! -d ".venv" ]; then
    echo "ERROR: Virtual environment not found!"
    echo "Please run: python3 -m venv .venv"
    exit 1
fi

# Activate virtual environment
source .venv/bin/activate

# Check if dependencies are installed
python3 -c "import speech_recognition" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "Installing dependencies..."
    pip install -r requirements.txt
fi

# Run the voice assistant
echo ""
echo "======================================================================"
echo "Starting Voice Assistant..."
echo "======================================================================"
echo ""
python3 voice_assistant.py
