#!/bin/bash

# MTBC Employee Handbook Chatbot - Unix/Linux/macOS Launcher
# This script sets up and launches the chatbot

echo ""
echo "========================================"
echo "MTBC Employee Handbook Chatbot Launcher"
echo "========================================"
echo ""

# Check Python installation
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 not found!"
    echo "Please install Python 3.8 or higher"
    exit 1
fi

# Get Python version
PYTHON_VERSION=$(python3 --version 2>&1 | awk '{print $2}')
echo "✓ Python $PYTHON_VERSION detected"
echo ""

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
    if [ $? -ne 0 ]; then
        echo "Error: Failed to create virtual environment"
        exit 1
    fi
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Check if requirements are installed
if ! pip show streamlit &> /dev/null; then
    echo ""
    echo "Installing required packages..."
    echo "This may take 2-5 minutes on first run..."
    echo ""
    pip install -r requirements.txt
    if [ $? -ne 0 ]; then
        echo "Error: Failed to install requirements"
        exit 1
    fi
fi

echo ""
echo "Starting MTBC Chatbot Launcher..."
echo ""

# Run launcher
python launcher.py
