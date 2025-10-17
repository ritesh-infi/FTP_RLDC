@echo off
REM Grid India API Data Fetcher - SFTP Windows Service Installer
REM This script installs the SFTP application as a Windows service

echo ================================================
echo Grid India API - SFTP Windows Service Installer
echo ================================================
echo.

REM Check if running as administrator
net session >nul 2>&1
if errorlevel 1 (
    echo ERROR: This script must be run as Administrator
    echo Right-click and select "Run as administrator"
    pause
    exit /b 1
)

REM Check if NSSM is available
where nssm >nul 2>&1
if errorlevel 1 (
    echo NSSM (Non-Sucking Service Manager) not found in PATH
    echo.
    echo Please download NSSM from https://nssm.cc/
    echo Extract it to a folder and add it to your PATH
    echo Or place nssm.exe in this directory
    echo.
    pause
    exit /b 1
)

REM Get current directory
set CURRENT_DIR=%CD%
echo Current directory: %CURRENT_DIR%

REM Check if Python is available
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python and try again
    pause
    exit /b 1
)

REM Check if main_sftp.py exists
if not exist "main_sftp.py" (
    echo ERROR: main_sftp.py not found in current directory
    echo Please run this script from the SFTP application directory
    pause
    exit /b 1
)

echo.
echo Installing Grid India API Data Fetcher (SFTP) as Windows Service...
echo.

REM Install the service
nssm install "GridIndiaAPI-SFTP" "python.exe" "%CURRENT_DIR%\main_sftp.py"
if errorlevel 1 (
    echo ERROR: Failed to install service
    pause
    exit /b 1
)

REM Set service description
nssm set "GridIndiaAPI-SFTP" Description "Grid India API Data Fetcher (SFTP) - Automatically fetches data and uploads to SFTP server"

REM Set working directory
nssm set "GridIndiaAPI-SFTP" AppDirectory "%CURRENT_DIR%"

REM Set startup type to automatic
nssm set "GridIndiaAPI-SFTP" Start SERVICE_AUTO_START

REM Set service to restart on failure
nssm set "GridIndiaAPI-SFTP" AppExit Default Restart

REM Set restart delay
nssm set "GridIndiaAPI-SFTP" AppRestartDelay 30000

echo.
echo Service installed successfully!
echo.

REM Ask if user wants to start the service
set /p start_service="Do you want to start the service now? (y/n): "
if /i "%start_service%"=="y" (
    echo Starting service...
    nssm start "GridIndiaAPI-SFTP"
    if errorlevel 1 (
        echo ERROR: Failed to start service
        echo You can start it manually from Services.msc
    ) else (
        echo Service started successfully!
    )
)

echo.
echo ================================================
echo Service Installation Complete!
echo ================================================
echo.
echo Service Name: GridIndiaAPI-SFTP
echo Status: %start_service%started
echo.
echo To manage the service:
echo   - Start: nssm start "GridIndiaAPI-SFTP"
echo   - Stop: nssm stop "GridIndiaAPI-SFTP"
echo   - Remove: nssm remove "GridIndiaAPI-SFTP"
echo   - Or use Services.msc (services.msc)
echo.
echo Log files will be created in: %CURRENT_DIR%
echo.

pause
