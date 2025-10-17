# Grid India API Data Fetcher - SFTP Windows Service Deployment

## 🎯 **Windows Service Deployment Guide**

This guide explains how to deploy the SFTP application as a Windows service on your whitelisted laptop.

## 🚀 **Quick Service Setup**

### **Step 1: Install as Windows Service**
```cmd
# Run as Administrator
install_windows_service_sftp.bat
```

### **Step 2: Manage Service**
```cmd
manage_service.bat
```

## 🔧 **Service Features**

### **✅ Automatic Operation**
- **Starts automatically** when Windows boots
- **Runs continuously** in the background
- **Restarts automatically** if it fails
- **No user interaction** required

### **✅ Service Management**
- **Start/Stop/Restart** service easily
- **Monitor service status** and logs
- **Automatic recovery** on failures
- **Background operation** without user login

## 📋 **Service Installation Process**

### **Prerequisites**
1. **Windows 10/11** (recommended)
2. **Python 3.8+** installed
3. **NSSM** (Non-Sucking Service Manager) installed
4. **Administrator privileges** for installation

### **Installation Steps**
1. **Download NSSM** from https://nssm.cc/
2. **Extract NSSM** to a folder and add to PATH
3. **Run as Administrator**: `install_windows_service_sftp.bat`
4. **Configure service** settings
5. **Start service** automatically

## 🛠️ **Service Configuration**

### **Service Settings**
- **Service Name**: `GridIndiaAPI-SFTP`
- **Startup Type**: Automatic
- **Recovery**: Restart on failure
- **Working Directory**: Application folder
- **Log File**: `grid_india_fetcher.log`

### **Service Management Commands**
```cmd
# Start service
nssm start "GridIndiaAPI-SFTP"

# Stop service
nssm stop "GridIndiaAPI-SFTP"

# Restart service
nssm restart "GridIndiaAPI-SFTP"

# Check status
sc query "GridIndiaAPI-SFTP"

# Remove service
nssm remove "GridIndiaAPI-SFTP"
```

## 🔍 **Service Monitoring**

### **Check Service Status**
```cmd
# Using NSSM
nssm status "GridIndiaAPI-SFTP"

# Using Windows Services
sc query "GridIndiaAPI-SFTP"

# Using Services Manager
services.msc
```

### **View Service Logs**
```cmd
# View log file
type grid_india_fetcher.log

# View recent entries
type grid_india_fetcher.log | more

# Monitor live logs
powershell Get-Content grid_india_fetcher.log -Wait
```

## 📊 **Service Operation**

### **What the Service Does**
1. **Fetches data** from Grid India API every 30 minutes
2. **Creates timestamped files** with current data
3. **Uploads to SFTP** server automatically
4. **Creates manifest files** for easy identification
5. **Cleans up** local files after upload
6. **Logs all operations** for monitoring

### **Service Lifecycle**
- **Installation**: Service is created and configured
- **Startup**: Service starts automatically on boot
- **Operation**: Continuous data fetching and uploading
- **Recovery**: Automatic restart on failures
- **Shutdown**: Graceful shutdown on system shutdown

## 🎯 **Expected Results**

### **✅ Successful Service Operation**
- Service starts automatically on boot
- Data fetched every 30 minutes
- Files uploaded to SFTP server
- Manifest files created
- Local files cleaned up
- Comprehensive logging

### **📊 File Structure on SFTP Server**
```
103.235.106.243:5793/uploads/
├── grid_india_data_20250113_143022.json    ← Latest data
├── latest_file_manifest_20250113_143022.json ← Points to latest
├── grid_india_data_20250113_120015.json    ← Previous data
└── latest_file_manifest_20250113_120015.json ← Previous manifest
```

## 🚨 **Troubleshooting Service Issues**

### **Common Service Problems**

#### **1. Service Won't Start**
```cmd
# Check service status
sc query "GridIndiaAPI-SFTP"

# Check service logs
type grid_india_fetcher.log

# Restart service
nssm restart "GridIndiaAPI-SFTP"
```

#### **2. Service Stops Unexpectedly**
```cmd
# Check service configuration
nssm status "GridIndiaAPI-SFTP"

# Check application logs
type grid_india_fetcher.log

# Restart service
nssm restart "GridIndiaAPI-SFTP"
```

#### **3. No Data Being Fetched**
```cmd
# Test API connection
python test_sftp_connection.py

# Check service status
sc query "GridIndiaAPI-SFTP"

# View recent logs
type grid_india_fetcher.log | more
```

### **Service Recovery**
```cmd
# Stop service
nssm stop "GridIndiaAPI-SFTP"

# Start service
nssm start "GridIndiaAPI-SFTP"

# Restart service
nssm restart "GridIndiaAPI-SFTP"
```

## 🔐 **Security Considerations**

### **Service Security**
- **Runs under SYSTEM account** (default)
- **No user interaction** required
- **Secure credential storage** in configuration
- **Encrypted SFTP connections**
- **Comprehensive logging** for audit

### **Network Security**
- **Whitelisted IP** for Grid India API
- **SFTP encryption** for file transfers
- **Secure authentication** methods
- **Firewall considerations** for SFTP port 5793

## 📞 **Service Management**

### **Daily Operations**
- **Monitor service status** regularly
- **Check log files** for errors
- **Verify data uploads** to SFTP server
- **Monitor system resources** usage

### **Maintenance Tasks**
- **Rotate log files** periodically
- **Clean up old files** if needed
- **Update configuration** if required
- **Monitor service performance**

## 🎯 **Quick Reference**

| Task | Command |
|------|---------|
| Install Service | `install_windows_service_sftp.bat` |
| Manage Service | `manage_service.bat` |
| Start Service | `nssm start "GridIndiaAPI-SFTP"` |
| Stop Service | `nssm stop "GridIndiaAPI-SFTP"` |
| Check Status | `sc query "GridIndiaAPI-SFTP"` |
| View Logs | `type grid_india_fetcher.log` |

## 🚀 **Ready for Production**

Your SFTP application is now ready to run as a Windows service on your whitelisted laptop and will automatically:

- ✅ **Start on boot** without user intervention
- ✅ **Fetch Grid India data** every 30 minutes
- ✅ **Upload to SFTP server** with timestamps
- ✅ **Create manifest files** for easy identification
- ✅ **Run continuously** in the background
- ✅ **Log all operations** for monitoring
- ✅ **Recover automatically** from failures

The service will provide reliable, automated data fetching and uploading with minimal maintenance required!
