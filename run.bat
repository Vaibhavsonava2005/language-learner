@echo off
rem Change directory to the folder where this script is located
cd /d "%~dp0"

echo Starting Language Learner...
echo Current Directory: %CD%

rem Check if python is accessible
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo.
    echo ERROR: Python is not found! 
    echo Please install Python from https://www.python.org/downloads/
    echo or make sure it is added to your system PATH.
    pause
    exit /b
)

python main.py
pause
