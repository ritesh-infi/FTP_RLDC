# Grid India API Data Fetcher - Simple Deployment Checklist

## 🎯 **Deployment Checklist**

Use this checklist to ensure successful deployment.

## ✅ **Pre-Deployment**

- [ ] **Windows 10/11** laptop available
- [ ] **Administrator privileges** on the laptop
- [ ] **Whitelisted IP** for Grid India API access
- [ ] **Internet connection** available
- [ ] **GridIndiaAPI_SFTP** folder copied to laptop

## 🚀 **Deployment Steps**

### **Step 1: Basic Setup**
- [ ] **Open Command Prompt** as Administrator
- [ ] **Navigate to folder**: `cd GridIndiaAPI_SFTP`
- [ ] **Run deployment**: `complete_deployment.bat`
- [ ] **Verify setup** completed successfully

### **Step 2: Start Service**
- [ ] **Start service**: `nssm start "GridIndiaAPI-SFTP"`
- [ ] **Check status**: `sc query "GridIndiaAPI-SFTP"`
- [ ] **Verify running**: Status shows "RUNNING"

### **Step 3: Verification**
- [ ] **Check logs**: `type grid_india_fetcher.log`
- [ ] **Test SFTP**: `python test_sftp_connection.py`
- [ ] **Check files**: `python sftp_file_manager.py list`
- [ ] **Check backup**: `python backup_manager.py stats`

## ✅ **Post-Deployment Verification**

### **Service Status**
- [ ] **Service running**: `sc query "GridIndiaAPI-SFTP"` shows "RUNNING"
- [ ] **Auto-startup**: Service starts automatically on boot
- [ ] **No errors**: Logs show successful operations

### **Data Fetching**
- [ ] **API connection**: Working (on whitelisted IP)
- [ ] **Data fetching**: Every 30 minutes
- [ ] **SFTP upload**: Files uploaded with timestamps
- [ ] **Manifest files**: Created for easy identification

### **Backup System**
- [ ] **Backup directory**: `data_backup/` folder created
- [ ] **4-day retention**: Old files cleaned up automatically
- [ ] **Daily backup**: Scheduled at 2:00 AM

## 🛠️ **Management Commands**

### **Service Management**
- [ ] **Start**: `nssm start "GridIndiaAPI-SFTP"`
- [ ] **Stop**: `nssm stop "GridIndiaAPI-SFTP"`
- [ ] **Restart**: `nssm restart "GridIndiaAPI-SFTP"`
- [ ] **Status**: `sc query "GridIndiaAPI-SFTP"`

### **Application Management**
- [ ] **View logs**: `type grid_india_fetcher.log`
- [ ] **Change interval**: `manage_interval.bat`
- [ ] **Run backup**: `python backup_manager.py`
- [ ] **Check stats**: `python backup_manager.py stats`

### **File Management**
- [ ] **List SFTP files**: `python sftp_file_manager.py list`
- [ ] **Download latest**: `python sftp_file_manager.py download latest`
- [ ] **Check backup**: `python backup_manager.py stats`

## 🚨 **Troubleshooting**

### **Common Issues**
- [ ] **Service won't start**: Check logs and restart
- [ ] **API connection failed**: Verify IP whitelist
- [ ] **SFTP upload failed**: Check server connection
- [ ] **Backup not working**: Check backup directory

### **Support Commands**
- [ ] **Test everything**: `python test_sftp_connection.py`
- [ ] **Check configuration**: `python -c "import json; print(json.dumps(json.load(open('config.json')), indent=2))"`
- [ ] **View logs**: `type grid_india_fetcher.log`
- [ ] **Check service**: `sc query "GridIndiaAPI-SFTP"`

## 🎯 **Success Criteria**

### **✅ Deployment Successful When:**
- [ ] **Service running** continuously
- [ ] **Data fetching** every 30 minutes
- [ ] **SFTP uploads** working with timestamps
- [ ] **Backup system** working (4-day retention)
- [ ] **Logs showing** successful operations
- [ ] **No critical errors** in logs

### **📊 Expected Results**
- [ ] **Files on SFTP**: `grid_india_data_YYYYMMDD_HHMMSS.json`
- [ ] **Manifest files**: `latest_file_manifest_YYYYMMDD_HHMMSS.json`
- [ ] **Local backup**: Files in `data_backup/` folder
- [ ] **Service status**: Running automatically

## 🚀 **Ready for Production**

Once all checklist items are completed, your application will:

- ✅ **Start automatically** on Windows boot
- ✅ **Fetch data** every 30 minutes
- ✅ **Upload to SFTP** server with timestamps
- ✅ **Create backup** files locally (4-day retention)
- ✅ **Run continuously** in the background
- ✅ **Log all operations** for monitoring

Your Grid India API Data Fetcher is now ready for production use! 🎉
