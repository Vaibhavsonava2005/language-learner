@echo off
echo --- DIAGNOSTIC MODE ---
echo 1. Checking current directory...
echo %CD%
pause

echo 2. checking script directory...
cd /d "%~dp0"
echo %CD%
pause

echo 3. Checking for Python command...
where python
if %errorlevel% neq 0 (
    echo Python command not found in PATH.
) else (
    echo Python found.
)
pause

echo 4. Checking Python version...
python --version
pause

echo 5. Attempting to run main.py...
python main.py
if %errorlevel% neq 0 (
    echo Failed to run main.py
)
pause
