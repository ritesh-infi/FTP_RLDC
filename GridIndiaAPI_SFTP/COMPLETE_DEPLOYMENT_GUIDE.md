# Grid India API Data Fetcher - Complete Deployment Guide

## 🎯 **Complete Deployment with Auto-Startup and 4-Day Backup**

This guide provides complete deployment instructions for automatic startup and 4-day data backup.

## 🚀 **Quick Deployment (One-Click)**

### **Step 1: Complete Setup**
```cmd
# Run as Administrator
complete_deployment.bat
```

This will:
- ✅ Install all dependencies
- ✅ Configure the application
- ✅ Test connections
- ✅ Set up automatic startup
- ✅ Create Windows service
- ✅ Configure 4-day backup
- ✅ Set up scheduled tasks

## 📋 **What You Get After Deployment**

### **✅ Automatic Features**
- **Auto-startup**: Starts automatically when Windows boots
- **Windows Service**: Runs continuously in background
- **Data Fetching**: Every 30 minutes from Grid India API
- **SFTP Upload**: Automatic upload with timestamps
- **4-Day Backup**: Automatic backup with cleanup
- **Manifest Files**: Easy identification of latest files

### **✅ Backup System**
- **Retention**: 4 days of data backup
- **Automatic Cleanup**: Removes files older than 4 days
- **Daily Backup**: Runs at 2:00 AM daily
- **Local Storage**: Backup files stored in `data_backup/` folder
- **Statistics**: Track backup file count and size

## 🔧 **Manual Deployment Steps**

### **Step 1: Basic Setup**
```cmd
# Install dependencies
pip install -r requirements.txt

# Setup configuration
python setup_sftp.py

# Test connections
python test_sftp_connection.py
```

### **Step 2: Auto-Startup Setup**
```cmd
# Run as Administrator
auto_startup_setup.bat
```

### **Step 3: Service Installation**
```cmd
# Download NSSM from https://nssm.cc/
# Place nssm.exe in application folder
# Run as Administrator
install_windows_service_sftp.bat
```

### **Step 4: Start Service**
```cmd
nssm start "GridIndiaAPI-SFTP"
```

## 📊 **Backup System Details**

### **Backup Configuration**
```json
{
    "backup": {
        "enabled": true,
        "retention_days": 4,
        "backup_directory": "data_backup"
    }
}
```

### **Backup Features**
- **Automatic Backup**: After each successful data fetch
- **Daily Cleanup**: Removes files older than 4 days
- **Timestamped Files**: Each backup has unique timestamp
- **Size Tracking**: Monitor backup storage usage
- **Statistics**: View backup file count and dates

### **Backup Commands**
```cmd
# Run backup manually
python backup_manager.py

# Check backup statistics
python backup_manager.py stats

# Cleanup old backups only
python backup_manager.py cleanup
```

## 🛠️ **Management Commands**

### **Service Management**
```cmd
# Start service
nssm start "GridIndiaAPI-SFTP"

# Stop service
nssm stop "GridIndiaAPI-SFTP"

# Restart service
nssm restart "GridIndiaAPI-SFTP"

# Check service status
sc query "GridIndiaAPI-SFTP"

# Remove service
nssm remove "GridIndiaAPI-SFTP"
```

### **Application Management**
```cmd
# Run once (testing)
python main_sftp_with_backup.py once

# Start continuous operation
python main_sftp_with_backup.py start

# Run backup only
python main_sftp_with_backup.py backup

# Manage application
manage_application.bat
```

### **File Management**
```cmd
# List SFTP files
python sftp_file_manager.py list

# Download latest file
python sftp_file_manager.py download latest

# Check backup stats
python backup_manager.py stats
```

## 📁 **File Structure After Deployment**

```
GridIndiaAPI_SFTP/
├── main_sftp_with_backup.py      # Main application with backup
├── backup_manager.py             # Backup management
├── sftp_file_manager.py          # SFTP file management
├── test_sftp_connection.py       # Connection testing
├── setup_sftp.py                 # Configuration setup
├── complete_deployment.bat       # Complete deployment
├── auto_startup_setup.bat        # Auto-startup setup
├── manage_application.bat         # Application management
├── data_backup/                  # Backup directory (created)
│   ├── 20250113_143022_grid_india_data_20250113_143022.json
│   ├── 20250113_120015_grid_india_data_20250113_120015.json
│   └── ...
├── config.json                   # Configuration
├── grid_india_fetcher.log        # Application logs
└── [Windows service files]
```

## 🔍 **Monitoring and Maintenance**

### **Log Files**
- **Application Logs**: `grid_india_fetcher.log`
- **Service Logs**: Windows Event Viewer
- **Backup Logs**: Console output during backup

### **Monitoring Commands**
```cmd
# View application logs
type grid_india_fetcher.log

# Check service status
sc query "GridIndiaAPI-SFTP"

# View recent logs
type grid_india_fetcher.log | more

# Monitor live logs
powershell Get-Content grid_india_fetcher.log -Wait
```

### **Backup Monitoring**
```cmd
# Check backup statistics
python backup_manager.py stats

# View backup directory
dir data_backup

# Check backup file sizes
dir data_backup /s
```

## 🚨 **Troubleshooting**

### **Common Issues**

#### **1. Service Won't Start**
```cmd
# Check service status
sc query "GridIndiaAPI-SFTP"

# Check service logs
type grid_india_fetcher.log

# Restart service
nssm restart "GridIndiaAPI-SFTP"
```

#### **2. Backup Not Working**
```cmd
# Test backup manually
python backup_manager.py

# Check backup directory
dir data_backup

# Check scheduled task
schtasks /query /tn "GridIndiaAPI_Backup"
```

#### **3. SFTP Upload Failed**
```cmd
# Test SFTP connection
python test_sftp_connection.py

# Check SFTP files
python sftp_file_manager.py list
```

### **Recovery Procedures**
```cmd
# Restart service
nssm restart "GridIndiaAPI-SFTP"

# Run backup manually
python backup_manager.py

# Test connections
python test_sftp_connection.py

# Check configuration
python -c "import json; print(json.dumps(json.load(open('config.json')), indent=2))"
```

## 📊 **Expected Results**

### **✅ Successful Deployment**
- **Service Status**: Running
- **Data Fetching**: Every 30 minutes
- **SFTP Uploads**: Files with timestamps
- **Backup System**: 4-day retention working
- **Logs**: No critical errors
- **Files**: Created on SFTP server

### **📁 SFTP Server Files**
```
103.235.106.243:5793/uploads/
├── grid_india_data_20250113_143022.json    ← Latest data
├── latest_file_manifest_20250113_143022.json ← Points to latest
├── grid_india_data_20250113_120015.json    ← Previous data
└── latest_file_manifest_20250113_120015.json ← Previous manifest
```

### **📁 Local Backup Files**
```
data_backup/
├── 20250113_143022_grid_india_data_20250113_143022.json
├── 20250113_120015_grid_india_data_20250113_120015.json
├── 20250112_180030_grid_india_data_20250112_180030.json
└── ... (4 days of backups)
```

## 🎯 **Quick Reference**

| Task | Command |
|------|---------|
| Complete Setup | `complete_deployment.bat` |
| Start Service | `nssm start "GridIndiaAPI-SFTP"` |
| Stop Service | `nssm stop "GridIndiaAPI-SFTP"` |
| Check Status | `sc query "GridIndiaAPI-SFTP"` |
| View Logs | `type grid_india_fetcher.log` |
| Run Backup | `python backup_manager.py` |
| Check Stats | `python backup_manager.py stats` |
| Manage App | `manage_application.bat` |

## 🚀 **Ready for Production**

Your application is now ready for production deployment with:

- ✅ **Automatic startup** on Windows boot
- ✅ **Windows service** for continuous operation
- ✅ **4-day data backup** with automatic cleanup
- ✅ **SFTP upload** with timestamps
- ✅ **Manifest files** for easy identification
- ✅ **Comprehensive logging** and monitoring
- ✅ **Management tools** for maintenance

Your Grid India API Data Fetcher is now fully automated and ready for production use! 🎉
