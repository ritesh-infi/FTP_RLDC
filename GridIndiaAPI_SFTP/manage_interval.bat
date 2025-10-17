@echo off
REM Grid India API Data Fetcher - Interval Manager
REM This script helps you change the data fetching interval

echo ================================================
echo Grid India API - Interval Manager
echo ================================================
echo.

:menu
echo Current interval settings:
python change_interval.py show
echo.
echo Choose an option:
echo 1. Change to 5 minutes (very frequent)
echo 2. Change to 15 minutes (high frequency)
echo 3. Change to 30 minutes (default)
echo 4. Change to 60 minutes (hourly)
echo 5. Change to 120 minutes (every 2 hours)
echo 6. Change to 240 minutes (every 4 hours)
echo 7. Change to 480 minutes (every 8 hours)
echo 8. Change to 1440 minutes (daily)
echo 9. Custom interval
echo 10. Restart service (apply changes)
echo 11. Exit
echo.

set /p choice="Enter your choice (1-11): "

if "%choice%"=="1" (
    echo.
    echo Changing interval to 5 minutes...
    python change_interval.py change 5
    echo.
    pause
    goto menu
)

if "%choice%"=="2" (
    echo.
    echo Changing interval to 15 minutes...
    python change_interval.py change 15
    echo.
    pause
    goto menu
)

if "%choice%"=="3" (
    echo.
    echo Changing interval to 30 minutes...
    python change_interval.py change 30
    echo.
    pause
    goto menu
)

if "%choice%"=="4" (
    echo.
    echo Changing interval to 60 minutes...
    python change_interval.py change 60
    echo.
    pause
    goto menu
)

if "%choice%"=="5" (
    echo.
    echo Changing interval to 120 minutes...
    python change_interval.py change 120
    echo.
    pause
    goto menu
)

if "%choice%"=="6" (
    echo.
    echo Changing interval to 240 minutes...
    python change_interval.py change 240
    echo.
    pause
    goto menu
)

if "%choice%"=="7" (
    echo.
    echo Changing interval to 480 minutes...
    python change_interval.py change 480
    echo.
    pause
    goto menu
)

if "%choice%"=="8" (
    echo.
    echo Changing interval to 1440 minutes (daily)...
    python change_interval.py change 1440
    echo.
    pause
    goto menu
)

if "%choice%"=="9" (
    echo.
    set /p custom="Enter custom interval in minutes: "
    echo Changing interval to %custom% minutes...
    python change_interval.py change %custom%
    echo.
    pause
    goto menu
)

if "%choice%"=="10" (
    echo.
    echo Restarting service to apply changes...
    nssm restart "GridIndiaAPI-SFTP"
    if errorlevel 1 (
        echo ERROR: Failed to restart service
    ) else (
        echo Service restarted successfully!
    )
    echo.
    pause
    goto menu
)

if "%choice%"=="11" (
    echo.
    echo Goodbye!
    exit /b 0
)

echo.
echo Invalid choice. Please try again.
echo.
goto menu
