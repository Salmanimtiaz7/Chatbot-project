@echo off
REM MTBC Employee Handbook Chatbot - Windows Launcher
REM This script sets up and launches the chatbot on Windows

setlocal enabledelayedexpansion

echo.
echo ========================================
echo MTBC Employee Handbook Chatbot Launcher
echo ========================================
echo.

REM Check Python installation
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python not found!
    echo Please install Python 3.8 or higher from https://www.python.org/
    pause
    exit /b 1
)

REM Check virtual environment
if not exist "venv\" (
    echo Creating virtual environment...
    python -m venv venv
    if errorlevel 1 (
        echo Error: Failed to create virtual environment
        pause
        exit /b 1
    )
)

REM Activate virtual environment
call venv\Scripts\activate.bat

REM Check if requirements are installed
pip show streamlit >nul 2>&1
if errorlevel 1 (
    echo.
    echo Installing required packages...
    echo This may take 2-5 minutes on first run...
    echo.
    pip install -r requirements.txt
    if errorlevel 1 (
        echo Error: Failed to install requirements
        pause
        exit /b 1
    )
)

REM Run launcher
echo.
echo Starting MTBC Chatbot Launcher...
echo.
python launcher.py

pause
