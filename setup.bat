@echo off
REM Selfie Studio Setup Script for Windows

echo.
echo ========================================
echo   Selfie Studio - Windows Setup
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed or not in PATH
    echo Please install Python from https://www.python.org
    pause
    exit /b 1
)

echo [1/3] Creating virtual environment...
python -m venv venv
if errorlevel 1 (
    echo Error creating virtual environment
    pause
    exit /b 1
)

echo [2/3] Activating virtual environment and installing dependencies...
call venv\Scripts\activate.bat
pip install --upgrade pip
pip install -r requirements.txt

echo.
echo [3/3] Setup complete!
echo.
echo To run the Selfie Studio:
echo   1. Run: venv\Scripts\activate.bat
echo   2. Run: python main.py
echo.
pause
