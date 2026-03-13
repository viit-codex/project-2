@echo off
title Health SymptomSense - Flask Application
color 0A

echo.
echo ============================================================
echo   HEALTH SYMPTOMSENSE - AI-POWERED DISEASE PREDICTION
echo ============================================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python from https://python.org
    pause
    exit /b 1
)

echo Python found - checking installation...
echo.

REM Check if main.py exists
if not exist "main.py" (
    echo ERROR: main.py not found!
    echo Please run this script from the project directory.
    pause
    exit /b 1
)

echo Starting Flask application...
echo.
echo IMPORTANT: Access the application at http://localhost:5000
echo Do NOT open index.html directly in browser!
echo.
echo Press Ctrl+C to stop the server
echo ============================================================
echo.

REM Start Flask application
python main.py

echo.
echo Application stopped. Press any key to exit...
pause >nul
