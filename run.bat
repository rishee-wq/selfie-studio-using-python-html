@echo off
REM Selfie Studio Launcher - Simple version

if not exist "venv\Scripts\python.exe" (
    echo Virtual environment not found. Running setup first...
    call setup.bat
)

echo Launching Selfie Studio...
cd /d "%~dp0"
venv\Scripts\python.exe main.py
pause

