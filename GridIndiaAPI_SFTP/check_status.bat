@echo off
echo ========================================
echo   Grid India API Data Fetcher Monitor
echo ========================================
echo.

echo 1. Checking Windows Service Status...
echo ----------------------------------------
sc query "GridIndiaAPI-SFTP" 2>nul
if %errorlevel% equ 0 (
    echo ✅ Service is installed
) else (
    echo ❌ Service not found
)
echo.

echo 2. Checking Recent Log Activity...
echo ----------------------------------------
if exist "grid_india_fetcher.log" (
    echo Last 5 log entries:
    powershell "Get-Content grid_india_fetcher.log -Tail 5" 2>nul
    echo.
) else (
    echo ❌ Log file not found
    echo.
)

echo 3. Checking Backup Files...
echo ----------------------------------------
if exist "data_backup" (
    echo Backup folder exists
    dir data_backup /b 2>nul | find /c /v "" > temp_count.txt
    set /p backup_count=<temp_count.txt
    del temp_count.txt
    echo Backup files count: %backup_count%
    echo.
) else (
    echo ❌ Backup folder not found
    echo.
)

echo 4. Checking Configuration...
echo ----------------------------------------
if exist "config.json" (
    echo ✅ Configuration file exists
    echo.
) else (
    echo ❌ Configuration file not found
    echo.
)

echo 5. Testing Connections...
echo ----------------------------------------
echo Testing API and SFTP connections...
python test_sftp_connection.py
echo.

echo 6. Checking SFTP Server Files...
echo ----------------------------------------
echo Listing files on SFTP server...
python sftp_file_manager.py list
echo.

echo 7. System Resources...
echo ----------------------------------------
echo CPU Usage:
wmic cpu get loadpercentage /value 2>nul | findstr "LoadPercentage"
echo.
echo Available Memory:
wmic OS get FreePhysicalMemory /value 2>nul | findstr "FreePhysicalMemory"
echo.

echo ========================================
echo   Monitoring Complete
echo ========================================
echo.
echo Press any key to exit...
pause >nul
