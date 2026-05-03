@echo off
REM Quick start script for Vera Message Engine (Windows)

echo 🚀 Vera Message Engine - Quick Start
echo ======================================
echo.

REM Check Python
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python not found. Please install Python 3.8+
    exit /b 1
)

for /f "tokens=*" %%i in ('python --version') do set PYTHON_VERSION=%%i
echo ✓ Python found: %PYTHON_VERSION%
echo.

REM Create virtual environment if needed
if not exist "venv" (
    echo 📦 Creating virtual environment...
    python -m venv venv
)

echo ✓ Virtual environment ready
echo.

REM Activate
echo 🔧 Installing dependencies...
call venv\Scripts\activate.bat
pip install -q -r requirements.txt

echo ✓ Dependencies installed
echo.

REM Generate test data
if not exist "test_contexts.json" (
    echo 📊 Generating test contexts...
    python generate_test_contexts.py
    echo ✓ Test contexts generated
    echo.
)

REM Start bot
echo 🌟 Starting Vera Message Engine...
echo    Bot running at http://localhost:5000
echo    Press Ctrl+C to stop
echo.

python app.py
