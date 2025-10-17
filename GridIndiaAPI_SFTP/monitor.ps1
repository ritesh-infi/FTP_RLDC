# Grid India API Data Fetcher - PowerShell Monitor
# Run this script to check the status of your application

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "   Grid India API Data Fetcher Monitor" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Function to check service status
function Check-ServiceStatus {
    Write-Host "1. Checking Windows Service Status..." -ForegroundColor Yellow
    Write-Host "----------------------------------------" -ForegroundColor Yellow
    
    $service = Get-Service -Name "GridIndiaAPI-SFTP" -ErrorAction SilentlyContinue
    if ($service) {
        if ($service.Status -eq "Running") {
            Write-Host "✅ Service is RUNNING" -ForegroundColor Green
            Write-Host "   Start Type: $($service.StartType)" -ForegroundColor Green
        } else {
            Write-Host "❌ Service is NOT RUNNING" -ForegroundColor Red
            Write-Host "   Status: $($service.Status)" -ForegroundColor Red
        }
    } else {
        Write-Host "❌ Service not found" -ForegroundColor Red
    }
    Write-Host ""
}

# Function to check log activity
function Check-LogActivity {
    Write-Host "2. Checking Recent Log Activity..." -ForegroundColor Yellow
    Write-Host "----------------------------------------" -ForegroundColor Yellow
    
    if (Test-Path "grid_india_fetcher.log") {
        $logContent = Get-Content "grid_india_fetcher.log" -Tail 5
        Write-Host "Last 5 log entries:" -ForegroundColor Green
        $logContent | ForEach-Object { Write-Host "   $_" -ForegroundColor White }
        
        # Check for errors
        $errorCount = (Get-Content "grid_india_fetcher.log" | Select-String -Pattern "ERROR|Exception|Failed" | Measure-Object).Count
        if ($errorCount -gt 0) {
            Write-Host "⚠️  Found $errorCount error(s) in logs" -ForegroundColor Yellow
        } else {
            Write-Host "✅ No errors found in recent logs" -ForegroundColor Green
        }
    } else {
        Write-Host "❌ Log file not found" -ForegroundColor Red
    }
    Write-Host ""
}

# Function to check backup files
function Check-BackupFiles {
    Write-Host "3. Checking Backup Files..." -ForegroundColor Yellow
    Write-Host "----------------------------------------" -ForegroundColor Yellow
    
    if (Test-Path "data_backup") {
        $backupFiles = Get-ChildItem "data_backup" -File
        $backupCount = $backupFiles.Count
        $totalSize = ($backupFiles | Measure-Object -Property Length -Sum).Sum
        
        Write-Host "✅ Backup folder exists" -ForegroundColor Green
        Write-Host "   Backup files: $backupCount" -ForegroundColor Green
        Write-Host "   Total size: $([math]::Round($totalSize/1MB, 2)) MB" -ForegroundColor Green
        
        # Check for recent files
        $recentFiles = $backupFiles | Where-Object { $_.LastWriteTime -gt (Get-Date).AddHours(-1) }
        if ($recentFiles.Count -gt 0) {
            Write-Host "✅ Recent backup files found" -ForegroundColor Green
        } else {
            Write-Host "⚠️  No recent backup files (last hour)" -ForegroundColor Yellow
        }
    } else {
        Write-Host "❌ Backup folder not found" -ForegroundColor Red
    }
    Write-Host ""
}

# Function to check configuration
function Check-Configuration {
    Write-Host "4. Checking Configuration..." -ForegroundColor Yellow
    Write-Host "----------------------------------------" -ForegroundColor Yellow
    
    if (Test-Path "config.json") {
        try {
            $config = Get-Content "config.json" | ConvertFrom-Json
            Write-Host "✅ Configuration file exists" -ForegroundColor Green
            Write-Host "   Interval: $($config.interval_minutes) minutes" -ForegroundColor Green
            Write-Host "   API URL: $($config.api.url)" -ForegroundColor Green
            Write-Host "   SFTP Host: $($config.sftp.host)" -ForegroundColor Green
        } catch {
            Write-Host "⚠️  Configuration file exists but may be corrupted" -ForegroundColor Yellow
        }
    } else {
        Write-Host "❌ Configuration file not found" -ForegroundColor Red
    }
    Write-Host ""
}

# Function to test connections
function Test-Connections {
    Write-Host "5. Testing Connections..." -ForegroundColor Yellow
    Write-Host "----------------------------------------" -ForegroundColor Yellow
    
    if (Test-Path "test_sftp_connection.py") {
        Write-Host "Running connection tests..." -ForegroundColor Green
        python test_sftp_connection.py
    } else {
        Write-Host "❌ Connection test script not found" -ForegroundColor Red
    }
    Write-Host ""
}

# Function to check SFTP server files
function Check-SFTPFiles {
    Write-Host "6. Checking SFTP Server Files..." -ForegroundColor Yellow
    Write-Host "----------------------------------------" -ForegroundColor Yellow
    
    if (Test-Path "sftp_file_manager.py") {
        Write-Host "Listing files on SFTP server..." -ForegroundColor Green
        python sftp_file_manager.py list
    } else {
        Write-Host "❌ SFTP file manager not found" -ForegroundColor Red
    }
    Write-Host ""
}

# Function to check system resources
function Check-SystemResources {
    Write-Host "7. Checking System Resources..." -ForegroundColor Yellow
    Write-Host "----------------------------------------" -ForegroundColor Yellow
    
    # CPU Usage
    $cpu = Get-WmiObject -Class Win32_Processor | Select-Object -First 1
    Write-Host "CPU Usage: $($cpu.LoadPercentage)%" -ForegroundColor Green
    
    # Memory Usage
    $memory = Get-WmiObject -Class Win32_OperatingSystem
    $totalMemory = [math]::Round($memory.TotalVisibleMemorySize / 1MB, 2)
    $freeMemory = [math]::Round($memory.FreePhysicalMemory / 1MB, 2)
    $usedMemory = $totalMemory - $freeMemory
    $memoryPercent = [math]::Round(($usedMemory / $totalMemory) * 100, 2)
    
    Write-Host "Memory Usage: $memoryPercent% ($usedMemory MB / $totalMemory MB)" -ForegroundColor Green
    
    # Disk Space
    $disk = Get-WmiObject -Class Win32_LogicalDisk -Filter "DeviceID='C:'"
    $diskFree = [math]::Round($disk.FreeSpace / 1GB, 2)
    $diskTotal = [math]::Round($disk.Size / 1GB, 2)
    $diskPercent = [math]::Round((($diskTotal - $diskFree) / $diskTotal) * 100, 2)
    
    Write-Host "Disk Usage: $diskPercent% ($diskFree GB free / $diskTotal GB total)" -ForegroundColor Green
    Write-Host ""
}

# Function to check Python processes
function Check-PythonProcesses {
    Write-Host "8. Checking Python Processes..." -ForegroundColor Yellow
    Write-Host "----------------------------------------" -ForegroundColor Yellow
    
    $pythonProcesses = Get-Process -Name "python" -ErrorAction SilentlyContinue
    if ($pythonProcesses) {
        Write-Host "✅ Python processes found:" -ForegroundColor Green
        $pythonProcesses | ForEach-Object {
            Write-Host "   PID: $($_.Id), CPU: $($_.CPU), Memory: $([math]::Round($_.WorkingSet / 1MB, 2)) MB" -ForegroundColor White
        }
    } else {
        Write-Host "❌ No Python processes found" -ForegroundColor Red
    }
    Write-Host ""
}

# Main execution
try {
    Check-ServiceStatus
    Check-LogActivity
    Check-BackupFiles
    Check-Configuration
    Test-Connections
    Check-SFTPFiles
    Check-SystemResources
    Check-PythonProcesses
    
    Write-Host "========================================" -ForegroundColor Cyan
    Write-Host "   Monitoring Complete" -ForegroundColor Cyan
    Write-Host "========================================" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "Press any key to exit..." -ForegroundColor Yellow
    $null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
} catch {
    Write-Host "Error during monitoring: $($_.Exception.Message)" -ForegroundColor Red
    Write-Host "Press any key to exit..." -ForegroundColor Yellow
    $null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
}
