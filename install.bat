@echo off
title Installing Project Dependencies
cd /d "%~dp0"

echo ===================================
echo Starting Setup Process...
echo ===================================

rem 1. Check Python installation
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo.
    echo [ERROR] Python is not installed or not added to PATH!
    echo Please install Python and check "Add python.exe to PATH".
    echo.
    pause
    exit /b
)

rem 2. Check and create venv
if not exist "venv" (
    echo [INFO] Virtual environment venv not found. Creating venv...
    python -m venv venv
    if %errorlevel% neq 0 (
        echo.
        echo [ERROR] Failed to create virtual environment!
        echo.
        pause
        exit /b
    )
    echo [OK] Virtual environment created successfully.
) else (
    echo [INFO] Virtual environment venv already exists.
)

rem 3. Activate venv
echo [INFO] Activating virtual environment...
call venv\Scripts\activate.bat
if %errorlevel% neq 0 (
    echo.
    echo [ERROR] Could not activate virtual environment!
    echo.
    pause
    exit /b
)

rem 4. Upgrade pip and install requirements
echo [INFO] Upgrading pip...
python -m pip install --upgrade pip

if exist requirements.txt (
    echo [INFO] Installing dependencies from requirements.txt...
    pip install -r requirements.txt
) else (
    echo [WARNING] requirements.txt not found! Skipping package installation.
)

echo.
echo ===================================
echo Setup Completed Successfully!
echo ===================================
pause