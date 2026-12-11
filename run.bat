@echo off

cd /d "%~dp0"

python -m pip install -r requirements.txt

if errorlevel 1 (
    echo Setup failed.  Make sure Python is installed and set to PATH.
    pause
    exit /b 1
)

python main.py

if errorlevel 1 pause