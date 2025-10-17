# Grid India API Data Fetcher - Deployment Instructions

## 🎯 **Simple Deployment Steps**

Follow these steps to deploy the Grid India API Data Fetcher on your Windows laptop.

## 📋 **Prerequisites**

- **Windows 10/11** laptop
- **Whitelisted IP** for Grid India API access
- **Administrator privileges** on the laptop
- **Internet connection**

## 🚀 **Quick Deployment (3 Steps)**

### **Step 1: Copy Files**
1. Copy the `GridIndiaAPI_SFTP` folder to your Windows laptop
2. Open Command Prompt as **Administrator**
3. Navigate to the folder: `cd GridIndiaAPI_SFTP`

### **Step 2: Run Complete Deployment**
```cmd
complete_deployment.bat
```

**That's it!** The script will automatically:
- ✅ Install Python dependencies
- ✅ Configure the application
- ✅ Test connections
- ✅ Set up automatic startup
- ✅ Create Windows service
- ✅ Configure 4-day backup
- ✅ Set up scheduled tasks

### **Step 3: Start the Service**
```cmd
nssm start "GridIndiaAPI-SFTP"
```

## ✅ **What Happens After Deployment**

### **Automatic Operation**
- **Starts automatically** when Windows boots
- **Fetches data** from Grid India API every 30 minutes
- **Uploads to SFTP** server with timestamps
- **Creates backup** files locally (4-day retention)
- **Runs continuously** in the background

### **Files Created**
- **On SFTP Server**: `grid_india_data_YYYYMMDD_HHMMSS.json`
- **Local Backup**: `data_backup/` folder with 4 days of data
- **Logs**: `grid_india_fetcher.log`

## 🛠️ **Management Commands**

### **Check Status**
```cmd
sc query "GridIndiaAPI-SFTP"
```

### **View Logs**
```cmd
type grid_india_fetcher.log
```

### **Change Interval**
```cmd
manage_interval.bat
```

### **Run Backup**
```cmd
python backup_manager.py
```

### **Stop Service**
```cmd
nssm stop "GridIndiaAPI-SFTP"
```

### **Start Service**
```cmd
nssm start "GridIndiaAPI-SFTP"
```

## 🔍 **Verification Steps**

### **1. Check Service is Running**
```cmd
sc query "GridIndiaAPI-SFTP"
```
Should show: `STATE: 4 RUNNING`

### **2. Check Logs**
```cmd
type grid_india_fetcher.log
```
Should show successful API calls and SFTP uploads.

### **3. Check SFTP Files**
```cmd
python sftp_file_manager.py list
```
Should show uploaded files with timestamps.

### **4. Check Backup**
```cmd
python backup_manager.py stats
```
Should show backup file statistics.

## 🚨 **Troubleshooting**

### **If Service Won't Start**
```cmd
# Check service status
sc query "GridIndiaAPI-SFTP"

# Check logs
type grid_india_fetcher.log

# Restart service
nssm restart "GridIndiaAPI-SFTP"
```

### **If API Connection Fails**
- Verify your IP is whitelisted for Grid India API
- Check internet connection
- Verify API credentials in `config.json`

### **If SFTP Upload Fails**
```cmd
# Test SFTP connection
python test_sftp_connection.py

# Check SFTP files
python sftp_file_manager.py list
```

## 📞 **Support Commands**

```cmd
# Test everything
python test_sftp_connection.py

# Show configuration
python -c "import json; print(json.dumps(json.load(open('config.json')), indent=2))"

# Check service
sc query "GridIndiaAPI-SFTP"

# View logs
type grid_india_fetcher.log
```

## 🎯 **Summary**

**For the person deploying:**

1. **Copy** `GridIndiaAPI_SFTP` folder to Windows laptop
2. **Run** `complete_deployment.bat` as Administrator
3. **Start** service with `nssm start "GridIndiaAPI-SFTP"`

**That's it!** The application will now:
- ✅ Start automatically on Windows boot
- ✅ Fetch data every 30 minutes
- ✅ Upload to SFTP server
- ✅ Create 4-day backup
- ✅ Run continuously in background

## 🚀 **Ready for Production**

Your Grid India API Data Fetcher is now fully automated and ready for production use! 🎉
