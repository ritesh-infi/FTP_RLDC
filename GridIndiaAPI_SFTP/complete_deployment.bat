@echo off
REM Grid India API Data Fetcher - Complete Deployment
REM This script sets up automatic startup, service, and 4-day backup

echo ================================================
echo Grid India API - Complete Deployment Setup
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

echo Setting up complete deployment with auto-startup and backup...
echo.

REM Step 1: Install Python dependencies
echo Step 1: Installing Python dependencies...
pip install -r requirements.txt
if errorlevel 1 (
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)
echo ✅ Dependencies installed

REM Step 2: Setup configuration
echo.
echo Step 2: Setting up configuration...
python setup_sftp.py
if errorlevel 1 (
    echo ERROR: Configuration setup failed
    pause
    exit /b 1
)
echo ✅ Configuration setup complete

REM Step 3: Test connections
echo.
echo Step 3: Testing connections...
python test_sftp_connection.py
if errorlevel 1 (
    echo WARNING: Connection test failed. This may be expected if not on whitelisted network.
    echo The application will work on your whitelisted Windows laptop.
)

REM Step 4: Create backup directory
echo.
echo Step 4: Setting up backup system...
if not exist "data_backup" mkdir "data_backup"
echo ✅ Backup directory created

REM Step 5: Create startup folder shortcut
echo.
echo Step 5: Setting up automatic startup...
set STARTUP_FOLDER=%APPDATA%\Microsoft\Windows\Start Menu\Programs\Startup
copy "startup_windows_sftp.bat" "%STARTUP_FOLDER%\GridIndiaAPI_Startup.bat"
echo ✅ Startup shortcut created

REM Step 6: Create scheduled backup task
echo.
echo Step 6: Setting up scheduled backup...
schtasks /create /tn "GridIndiaAPI_Backup" /tr "%CD%\backup_manager.py" /sc daily /st 02:00 /f
echo ✅ Scheduled backup task created

REM Step 7: Install Windows service (if NSSM available)
echo.
echo Step 7: Installing Windows service...
if exist "nssm.exe" (
    nssm install "GridIndiaAPI-SFTP" "python.exe" "%CD%\main_sftp_with_backup.py"
    nssm set "GridIndiaAPI-SFTP" Description "Grid India API Data Fetcher (SFTP) with 4-day backup"
    nssm set "GridIndiaAPI-SFTP" AppDirectory "%CD%"
    nssm set "GridIndiaAPI-SFTP" Start SERVICE_AUTO_START
    nssm set "GridIndiaAPI-SFTP" AppExit Default Restart
    nssm set "GridIndiaAPI-SFTP" AppRestartDelay 30000
    echo ✅ Windows service installed
) else (
    echo ⚠️  NSSM not found. Service installation skipped.
    echo    Download NSSM from https://nssm.cc/ and place nssm.exe in this folder
    echo    Then run: install_windows_service_sftp.bat
)

REM Step 8: Create management scripts
echo.
echo Step 8: Creating management scripts...
(
echo @echo off
echo echo Grid India API Data Fetcher - Management
echo echo.
echo echo Choose an option:
echo echo 1. Start Service
echo echo 2. Stop Service
echo echo 3. Check Status
echo echo 4. View Logs
echo echo 5. Run Backup
echo echo 6. Check Backup Stats
echo echo 7. Exit
echo echo.
echo set /p choice="Enter your choice (1-7): "
echo.
echo if "%%choice%%"=="1" (
echo     nssm start "GridIndiaAPI-SFTP"
echo     echo Service started
echo ^)
echo if "%%choice%%"=="2" (
echo     nssm stop "GridIndiaAPI-SFTP"
echo     echo Service stopped
echo ^)
echo if "%%choice%%"=="3" (
echo     sc query "GridIndiaAPI-SFTP"
echo ^)
echo if "%%choice%%"=="4" (
echo     type grid_india_fetcher.log
echo ^)
echo if "%%choice%%"=="5" (
echo     python backup_manager.py
echo ^)
echo if "%%choice%%"=="6" (
echo     python backup_manager.py stats
echo ^)
echo if "%%choice%%"=="7" (
echo     exit
echo ^)
echo pause
) > "manage_application.bat"
echo ✅ Management script created

echo.
echo ================================================
echo Complete Deployment Setup Finished!
echo ================================================
echo.
echo Your application is now configured for:
echo   ✅ Automatic startup on Windows boot
echo   ✅ Windows service (if NSSM available)
echo   ✅ 4-day data backup with automatic cleanup
echo   ✅ Daily backup at 2:00 AM
echo   ✅ SFTP upload with timestamps
echo   ✅ Manifest files for easy identification
echo.
echo Management Commands:
echo   - Start service: nssm start "GridIndiaAPI-SFTP"
echo   - Stop service: nssm stop "GridIndiaAPI-SFTP"
echo   - Check status: sc query "GridIndiaAPI-SFTP"
echo   - View logs: type grid_india_fetcher.log
echo   - Run backup: python backup_manager.py
echo   - Check stats: python backup_manager.py stats
echo   - Manage app: manage_application.bat
echo.
echo To start the service now:
echo   nssm start "GridIndiaAPI-SFTP"
echo.
pause
