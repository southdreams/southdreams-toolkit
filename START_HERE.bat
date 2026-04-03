@echo off
:: ====================================================
::   SOUTHDREAMS TOOLKIT — Windows Launcher
::   Double-click this to open the toolkit.
:: ====================================================

title SouthDreams Toolkit

:: Check Python
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Python is not installed.
    echo Go to https://www.python.org/downloads/ and install it.
    echo Make sure to check "Add Python to PATH" during install.
    pause
    exit /b 1
)

:: Install Pillow if needed
python -c "from PIL import Image" >nul 2>&1
if %errorlevel% neq 0 (
    echo Installing Pillow...
    pip install Pillow --quiet
)

:: Launch the GUI
python "%~dp0src\launcher.py"
