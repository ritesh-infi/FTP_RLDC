@echo off
REM Grid India API Data Fetcher - SFTP Service Management
REM This script helps manage the Windows service

echo ================================================
echo Grid India API - SFTP Service Management
echo ================================================
echo.

:menu
echo Choose an option:
echo 1. Start Service
echo 2. Stop Service
echo 3. Restart Service
echo 4. Check Service Status
echo 5. View Service Logs
echo 6. Uninstall Service
echo 7. Exit
echo.

set /p choice="Enter your choice (1-7): "

if "%choice%"=="1" (
    echo.
    echo Starting GridIndiaAPI-SFTP service...
    nssm start "GridIndiaAPI-SFTP"
    if errorlevel 1 (
        echo ERROR: Failed to start service
    ) else (
        echo Service started successfully!
    )
    echo.
    pause
    goto menu
)

if "%choice%"=="2" (
    echo.
    echo Stopping GridIndiaAPI-SFTP service...
    nssm stop "GridIndiaAPI-SFTP"
    if errorlevel 1 (
        echo ERROR: Failed to stop service
    ) else (
        echo Service stopped successfully!
    )
    echo.
    pause
    goto menu
)

if "%choice%"=="3" (
    echo.
    echo Restarting GridIndiaAPI-SFTP service...
    nssm stop "GridIndiaAPI-SFTP"
    timeout /t 3 /nobreak >nul
    nssm start "GridIndiaAPI-SFTP"
    if errorlevel 1 (
        echo ERROR: Failed to restart service
    ) else (
        echo Service restarted successfully!
    )
    echo.
    pause
    goto menu
)

if "%choice%"=="4" (
    echo.
    echo Checking service status...
    sc query "GridIndiaAPI-SFTP"
    echo.
    pause
    goto menu
)

if "%choice%"=="5" (
    echo.
    echo Viewing service logs...
    if exist "grid_india_fetcher.log" (
        echo Recent log entries:
        echo ================================================
        type grid_india_fetcher.log | more
    ) else (
        echo No log file found. The service may not have run yet.
    )
    echo.
    pause
    goto menu
)

if "%choice%"=="6" (
    echo.
    echo WARNING: This will uninstall the service!
    set /p confirm="Are you sure? (yes/no): "
    if /i "%confirm%"=="yes" (
        echo Uninstalling service...
        nssm remove "GridIndiaAPI-SFTP"
        if errorlevel 1 (
            echo ERROR: Failed to uninstall service
        ) else (
            echo Service uninstalled successfully!
        )
    ) else (
        echo Service uninstall cancelled.
    )
    echo.
    pause
    goto menu
)

if "%choice%"=="7" (
    echo.
    echo Goodbye!
    exit /b 0
)

echo.
echo Invalid choice. Please try again.
echo.
goto menu
