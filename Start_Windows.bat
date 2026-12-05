@echo off
cd /d "%~dp0"
echo ============================================
echo   PulseLens AI - Windows Launcher
echo ============================================
where python >nul 2>nul
if %errorlevel% neq 0 (
    echo [ERROR] Python is not installed or not in PATH.
    echo Please install Python 3.9+ from https://www.python.org/downloads/
    pause
    exit /b 1
)
python start.py
pause
