@echo off
REM Quick Setup with SFTP Credentials
REM This script sets up the application with your specific SFTP credentials

echo ================================================
echo Grid India API Data Fetcher - SFTP Quick Setup
echo ================================================
echo.

REM Check if Python is installed
echo Checking Python installation...
python --version >nul 2>&1
if errorlevel 1 (
    echo.
    echo ERROR: Python is not installed or not in PATH
    echo.
    echo Please install Python from https://www.python.org/downloads/
    echo Make sure to check "Add Python to PATH" during installation
    echo.
    pause
    exit /b 1
)

echo Python is installed.
echo.

REM Install requirements
echo Installing Python dependencies...
pip install -r requirements.txt
if errorlevel 1 (
    echo.
    echo ERROR: Failed to install requirements
    echo Please check your internet connection and try again
    echo.
    pause
    exit /b 1
)

echo.
echo Dependencies installed successfully!
echo.

REM Run quick setup with SFTP credentials
echo Running quick setup with your SFTP credentials...
echo.
python setup_sftp.py
if errorlevel 1 (
    echo.
    echo Setup failed. Please check the configuration.
    echo.
    pause
    exit /b 1
)

echo.
echo ================================================
echo SFTP Quick Setup Complete!
echo ================================================
echo.
echo Your application is configured with:
echo   - Grid India API: Pre-configured
echo   - SFTP Server: 103.235.106.243:5793
echo   - SFTP Username: ptcftp
echo   - Schedule: Every 30 minutes
echo.
echo To start the application:
echo   - Run: python main_sftp.py start
echo.
echo To test the setup:
echo   python test_sftp_connection.py
echo.
echo To run once for testing:
echo   python main_sftp.py once
echo.
pause
