# Grid India API Data Fetcher - Windows Monitoring Guide

## 🎯 **How to Monitor Your Application on Windows**

This guide shows you multiple ways to check if your Grid India API Data Fetcher is running properly on Windows.

## 🔍 **Method 1: Check Windows Service Status (Recommended)**

### **Using Command Prompt:**
```cmd
# Check if the service is running
sc query "GridIndiaAPI-SFTP"

# Expected output if running:
# SERVICE_NAME: GridIndiaAPI-SFTP
# STATE: 4 RUNNING
# START_TYPE: 2 AUTO_START
```

### **Using PowerShell:**
```powershell
# Check service status
Get-Service -Name "GridIndiaAPI-SFTP"

# Expected output if running:
# Status: Running
# StartType: Automatic
```

### **Using Services Manager (GUI):**
1. Press `Windows + R`, type `services.msc`, press Enter
2. Look for "GridIndiaAPI-SFTP" in the list
3. Check if Status shows "Running"
4. Check if Start Type shows "Automatic"

## 📊 **Method 2: Check Application Logs**

### **View Recent Activity:**
```cmd
# Navigate to your application folder
cd C:\GridIndiaAPI_SFTP

# View the latest log entries
type grid_india_fetcher.log

# View last 20 lines
powershell "Get-Content grid_india_fetcher.log -Tail 20"
```

### **Monitor Logs in Real-Time:**
```cmd
# Watch logs as they update (like tail -f in Linux)
powershell "Get-Content grid_india_fetcher.log -Wait -Tail 10"
```

### **Search for Specific Information:**
```cmd
# Search for successful operations
findstr "SUCCESS" grid_india_fetcher.log

# Search for errors
findstr "ERROR" grid_india_fetcher.log

# Search for API calls
findstr "API" grid_india_fetcher.log
```

## 🔄 **Method 3: Check File Activity**

### **Check if New Files Are Being Created:**
```cmd
# List files in your application directory
dir C:\GridIndiaAPI_SFTP

# Check backup folder
dir C:\GridIndiaAPI_SFTP\data_backup

# Check for recent files (last 1 hour)
forfiles /p C:\GridIndiaAPI_SFTP /m *.json /c "cmd /c echo @path @fdate @ftime" /d -1
```

### **Check SFTP Server Files:**
```cmd
# Use the file manager to check SFTP server
python sftp_file_manager.py list

# Check latest file
python sftp_file_manager.py download latest
```

## ⚙️ **Method 4: Check Process Activity**

### **Using Task Manager:**
1. Press `Ctrl + Shift + Esc` to open Task Manager
2. Go to "Details" tab
3. Look for "python.exe" processes
4. Check if the process is using CPU/memory

### **Using Command Prompt:**
```cmd
# Check Python processes
tasklist | findstr python

# Check specific process details
wmic process where "name='python.exe'" get processid,commandline
```

## 📈 **Method 5: Check System Resources**

### **Monitor CPU and Memory Usage:**
```cmd
# Check system performance
wmic cpu get loadpercentage /value

# Check memory usage
wmic OS get TotalVisibleMemorySize,FreePhysicalMemory /value

# Check disk space
wmic logicaldisk get size,freespace,caption
```

## 🚨 **Method 6: Check for Errors**

### **Windows Event Logs:**
```cmd
# Check Windows Event Log for service events
eventvwr.msc

# Or use command line
wevtutil qe System /c:10 /rd:true /f:text /q:"*[System[Provider[@Name='Service Control Manager']]]"
```

### **Check Application Errors:**
```cmd
# Look for error patterns in logs
findstr /i "error\|exception\|failed\|timeout" grid_india_fetcher.log
```

## 🔧 **Method 7: Test Connections**

### **Test API Connection:**
```cmd
# Run the connection test
python test_sftp_connection.py

# Expected output:
# ✅ API Connection: SUCCESS
# ✅ SFTP Connection: SUCCESS
```

### **Test SFTP Upload:**
```cmd
# Test SFTP file operations
python sftp_file_manager.py test
```

## 📱 **Method 8: Create a Monitoring Dashboard**

### **Create a Simple Monitor Script:**
```cmd
# Create monitor.bat
echo @echo off > monitor.bat
echo echo Checking Grid India API Data Fetcher Status... >> monitor.bat
echo echo. >> monitor.bat
echo echo 1. Service Status: >> monitor.bat
echo sc query "GridIndiaAPI-SFTP" >> monitor.bat
echo echo. >> monitor.bat
echo echo 2. Recent Log Entries: >> monitor.bat
echo powershell "Get-Content grid_india_fetcher.log -Tail 5" >> monitor.bat
echo echo. >> monitor.bat
echo echo 3. Backup Files: >> monitor.bat
echo dir data_backup /b >> monitor.bat
echo echo. >> monitor.bat
echo echo 4. SFTP Server Files: >> monitor.bat
echo python sftp_file_manager.py list >> monitor.bat
echo pause >> monitor.bat
```

### **Run the Monitor:**
```cmd
# Execute the monitor
monitor.bat
```

## 🎯 **Method 9: Automated Monitoring**

### **Create a Scheduled Task for Monitoring:**
```cmd
# Create a monitoring task that runs every 5 minutes
schtasks /create /tn "GridIndiaAPI Monitor" /tr "C:\GridIndiaAPI_SFTP\monitor.bat" /sc minute /mo 5 /ru SYSTEM
```

### **Create Email Alerts (Optional):**
```cmd
# Create alert.bat for email notifications
echo @echo off > alert.bat
echo echo Grid India API Data Fetcher Alert >> alert.bat
echo echo Service Status: >> alert.bat
echo sc query "GridIndiaAPI-SFTP" >> alert.bat
echo echo Recent Activity: >> alert.bat
echo powershell "Get-Content grid_india_fetcher.log -Tail 3" >> alert.bat
echo pause >> alert.bat
```

## 📊 **Method 10: Check Backup Statistics**

### **View Backup Information:**
```cmd
# Check backup statistics
python backup_manager.py stats

# Expected output:
# Backup Statistics:
# Total backup files: 15
# Total size: 2.5 MB
# Oldest file: 2025-01-10
# Newest file: 2025-01-13
```

## 🚨 **Troubleshooting Common Issues**

### **Service Not Running:**
```cmd
# Start the service
nssm start "GridIndiaAPI-SFTP"

# Check why it's not running
nssm status "GridIndiaAPI-SFTP"
```

### **No New Files Being Created:**
```cmd
# Check if API is accessible
python test_sftp_connection.py

# Check if service is running
sc query "GridIndiaAPI-SFTP"

# Check logs for errors
type grid_india_fetcher.log
```

### **SFTP Upload Failures:**
```cmd
# Test SFTP connection
python test_sftp_connection.py

# Check SFTP server status
python sftp_file_manager.py test
```

## 🎯 **Quick Monitoring Checklist**

### **Daily Checks:**
- [ ] Service is running (`sc query "GridIndiaAPI-SFTP"`)
- [ ] New files are being created (check `data_backup` folder)
- [ ] No errors in logs (`type grid_india_fetcher.log`)
- [ ] SFTP uploads are working (`python sftp_file_manager.py list`)

### **Weekly Checks:**
- [ ] Backup files are being cleaned up
- [ ] Disk space is sufficient
- [ ] Service is starting automatically
- [ ] No memory leaks or high CPU usage

### **Monthly Checks:**
- [ ] Review all logs for patterns
- [ ] Check backup statistics
- [ ] Verify SFTP server connectivity
- [ ] Update configuration if needed

## 🎉 **Summary**

**The easiest way to monitor your application:**

1. **Check service status**: `sc query "GridIndiaAPI-SFTP"`
2. **View recent logs**: `type grid_india_fetcher.log`
3. **Check new files**: `dir data_backup`
4. **Test connections**: `python test_sftp_connection.py`

**If everything shows "SUCCESS" and you see new files being created, your application is running perfectly!** 🎯
