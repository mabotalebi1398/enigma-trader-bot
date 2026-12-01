@echo off
title Running Streamlit Application
cd /d "%~dp0"

rem 1. Check venv existence
if not exist "venv\Scripts\activate.bat" (
    echo.
    echo [ERROR] Virtual environment venv not found!
    echo Please run install.bat first to set up the environment.
    echo.
    pause
    exit /b
)

rem 2. Activate venv
echo [INFO] Activating virtual environment...
call venv\Scripts\activate.bat

rem 3. Run Streamlit app
echo [INFO] Starting Streamlit App...
python -m streamlit run app.py

echo.
echo [INFO] Streamlit app has stopped.
pause