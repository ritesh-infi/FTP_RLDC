@echo off
echo ========================================
echo   Grid India API Data Fetcher
echo   Real-Time Log Monitor
echo ========================================
echo.
echo Watching logs for activity...
echo Press Ctrl+C to stop monitoring
echo.

:loop
cls
echo ========================================
echo   Grid India API Data Fetcher
echo   Real-Time Log Monitor
echo ========================================
echo.
echo Current Time: %date% %time%
echo.

echo Service Status:
sc query "GridIndiaAPI-SFTP" | findstr "STATE"
echo.

echo Recent Log Activity (Last 10 lines):
if exist "grid_india_fetcher.log" (
    powershell "Get-Content grid_india_fetcher.log -Tail 10"
) else (
    echo Log file not found
)
echo.

echo Backup Files (Last 5):
if exist "data_backup" (
    dir data_backup /b /o-d | findstr /v "Directory" | head -5
) else (
    echo Backup folder not found
)
echo.

echo ========================================
echo Monitoring... (Press Ctrl+C to stop)
echo ========================================

timeout /t 30 /nobreak >nul
goto loop
