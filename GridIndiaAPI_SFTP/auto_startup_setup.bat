@echo off
REM Grid India API Data Fetcher - Auto Startup Setup
REM This script sets up automatic startup and data backup

echo ================================================
echo Grid India API - Auto Startup and Backup Setup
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

echo Setting up automatic startup and data backup...
echo.

REM Create startup folder shortcut
echo Creating startup shortcut...
set STARTUP_FOLDER=%APPDATA%\Microsoft\Windows\Start Menu\Programs\Startup
copy "startup_windows_sftp.bat" "%STARTUP_FOLDER%\GridIndiaAPI_Startup.bat"
echo ✅ Startup shortcut created

REM Create data backup folder
echo Creating data backup folder...
if not exist "data_backup" mkdir "data_backup"
echo ✅ Data backup folder created

REM Create backup script
echo Creating backup management script...
(
echo @echo off
echo REM Grid India API Data Backup Manager
echo echo Starting data backup process...
echo.
echo REM Keep only last 4 days of data
echo forfiles /p "data_backup" /s /m *.json /d -4 /c "cmd /c del @path"
echo.
echo REM Copy current data to backup
echo if exist "*.json" copy "*.json" "data_backup\"
echo.
echo echo Data backup completed.
) > "backup_manager.bat"
echo ✅ Backup script created

REM Create scheduled task for backup
echo Creating scheduled backup task...
schtasks /create /tn "GridIndiaAPI_Backup" /tr "%CD%\backup_manager.bat" /sc daily /st 02:00 /f
echo ✅ Scheduled backup task created

REM Create service installation
echo Installing as Windows service...
if exist "nssm.exe" (
    nssm install "GridIndiaAPI-SFTP" "python.exe" "%CD%\main_sftp.py"
    nssm set "GridIndiaAPI-SFTP" Description "Grid India API Data Fetcher (SFTP) - Automatically fetches data and uploads to SFTP server"
    nssm set "GridIndiaAPI-SFTP" AppDirectory "%CD%"
    nssm set "GridIndiaAPI-SFTP" Start SERVICE_AUTO_START
    nssm set "GridIndiaAPI-SFTP" AppExit Default Restart
    nssm set "GridIndiaAPI-SFTP" AppRestartDelay 30000
    echo ✅ Windows service installed
) else (
    echo ⚠️  NSSM not found. Service installation skipped.
    echo    Download NSSM from https://nssm.cc/ and place nssm.exe in this folder
)

echo.
echo ================================================
echo Auto Startup Setup Complete!
echo ================================================
echo.
echo Your application is now configured for:
echo   ✅ Automatic startup on Windows boot
echo   ✅ Windows service (if NSSM available)
echo   ✅ Daily data backup (4 days retention)
echo   ✅ Automatic data cleanup
echo.
echo To start the service:
echo   nssm start "GridIndiaAPI-SFTP"
echo.
echo To check service status:
echo   sc query "GridIndiaAPI-SFTP"
echo.
pause
