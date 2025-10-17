@echo off
REM Grid India API Data Fetcher - SFTP Windows Startup Script
REM This script is designed to run on a whitelisted Windows laptop

echo ================================================
echo Grid India API Data Fetcher - SFTP Windows Startup
echo ================================================
echo.

REM Check if running from correct directory
if not exist "main_sftp.py" (
    echo ERROR: main_sftp.py not found in current directory
    echo Please run this script from the SFTP application directory
    pause
    exit /b 1
)

REM Check if Python is available
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python and try again
    pause
    exit /b 1
)

REM Check if configuration exists
if not exist "config.json" (
    echo Configuration not found. Running setup...
    echo.
    python setup_sftp.py
    if errorlevel 1 (
        echo Setup failed. Please check the configuration.
        pause
        exit /b 1
    )
    echo.
)

REM Test configuration before starting
echo Testing configuration...
python test_sftp_connection.py
if errorlevel 1 (
    echo Configuration test failed. Please check your settings.
    pause
    exit /b 1
)

echo.
echo Configuration test passed!
echo.

REM Update date to current date
echo Updating API request date to current date...
python -c "
import json
from datetime import datetime
with open('config.json', 'r') as f:
    config = json.load(f)
config['api']['request_data']['Date'] = datetime.now().strftime('%d-%m-%Y')
with open('config.json', 'w') as f:
    json.dump(config, f, indent=4)
print('Date updated to:', datetime.now().strftime('%d-%m-%Y'))
"

echo.
echo ================================================
echo Starting Grid India API Data Fetcher - SFTP
echo ================================================
echo.
echo The application will:
echo   - Fetch data from Grid India API every 30 minutes
echo   - Upload JSON files to your SFTP server
echo   - Create manifest files for easy identification
echo   - Log all activities to grid_india_fetcher.log
echo.
echo Press Ctrl+C to stop the application
echo.

REM Start the main application
python main_sftp.py start

echo.
echo Application stopped.
pause
