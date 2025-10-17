# Grid India API Data Fetcher - SFTP Deployment Checklist

## 🎯 **Complete Deployment Checklist**

Use this checklist to ensure successful deployment of the SFTP application on your whitelisted Windows laptop.

## 📋 **Pre-Deployment Checklist**

### **System Requirements**
- [ ] **Windows 10/11** (recommended)
- [ ] **Python 3.8+** installed and in PATH
- [ ] **Administrator privileges** available
- [ ] **Internet connection** for API access
- [ ] **SFTP server access** (103.235.106.243:5793)

### **Files to Deploy**
- [ ] **GridIndiaAPI_SFTP** folder copied to Windows laptop
- [ ] **All files** present in the folder
- [ ] **Read permissions** on all files
- [ ] **Write permissions** for log files

## 🚀 **Deployment Steps**

### **Step 1: Basic Setup**
- [ ] **Copy folder** to Windows laptop
- [ ] **Open Command Prompt** as Administrator
- [ ] **Navigate to folder**: `cd GridIndiaAPI_SFTP`
- [ ] **Run setup**: `quick_setup_sftp.bat`
- [ ] **Verify setup** completed successfully

### **Step 2: Test Configuration**
- [ ] **Test API connection**: `python test_sftp_connection.py`
- [ ] **Verify SFTP connection** works
- [ ] **Check configuration** file created
- [ ] **Verify credentials** are correct

### **Step 3: Test Single Run**
- [ ] **Run once**: `python main_sftp.py once`
- [ ] **Check log file**: `type grid_india_fetcher.log`
- [ ] **Verify file creation** locally
- [ ] **Check SFTP upload** (if possible)

### **Step 4: Service Installation (Optional)**
- [ ] **Download NSSM** from https://nssm.cc/
- [ ] **Install NSSM** and add to PATH
- [ ] **Run service installer**: `install_windows_service_sftp.bat`
- [ ] **Verify service** installed successfully
- [ ] **Start service** and check status

## 🔍 **Testing Checklist**

### **API Connection Test**
- [ ] **Grid India API** connection successful
- [ ] **API response** received
- [ ] **Data structure** is correct
- [ ] **Authentication** working

### **SFTP Connection Test**
- [ ] **SFTP server** connection successful
- [ ] **Directory access** working
- [ ] **File upload** successful
- [ ] **File download** successful

### **Application Test**
- [ ] **Single run** completes successfully
- [ ] **JSON file** created with timestamp
- [ ] **Manifest file** created
- [ ] **Local cleanup** working
- [ ] **Logging** working properly

## 📊 **Expected Results**

### **✅ Successful Deployment**
- [ ] **Configuration file** created with correct settings
- [ ] **API connection** working on whitelisted IP
- [ ] **SFTP connection** working to your server
- [ ] **Data fetching** working every 30 minutes
- [ ] **File uploads** working with timestamps
- [ ] **Manifest files** created for easy identification
- [ ] **Service running** continuously (if installed)

### **📁 File Structure on SFTP Server**
- [ ] **Data files**: `grid_india_data_YYYYMMDD_HHMMSS.json`
- [ ] **Manifest files**: `latest_file_manifest_YYYYMMDD_HHMMSS.json`
- [ ] **Files uploaded** with correct timestamps
- [ ] **Directory structure** maintained

## 🛠️ **Management Commands**

### **Service Management**
- [ ] **Start service**: `nssm start "GridIndiaAPI-SFTP"`
- [ ] **Stop service**: `nssm stop "GridIndiaAPI-SFTP"`
- [ ] **Check status**: `sc query "GridIndiaAPI-SFTP"`
- [ ] **View logs**: `type grid_india_fetcher.log`

### **Application Management**
- [ ] **Run once**: `python main_sftp.py once`
- [ ] **Start continuous**: `python main_sftp.py start`
- [ ] **Test connections**: `python test_sftp_connection.py`
- [ ] **Manage files**: `python sftp_file_manager.py list`

## 🚨 **Troubleshooting Checklist**

### **Common Issues**
- [ ] **Python not found**: Install Python and add to PATH
- [ ] **Dependencies missing**: Run `pip install -r requirements.txt`
- [ ] **API connection failed**: Check IP whitelist and internet
- [ ] **SFTP connection failed**: Check server status and credentials
- [ ] **Service won't start**: Check NSSM installation and permissions

### **Support Commands**
- [ ] **Test everything**: `python test_sftp_connection.py`
- [ ] **Show configuration**: `python -c "import json; print(json.dumps(json.load(open('config.json')), indent=2))"`
- [ ] **Check service**: `sc query "GridIndiaAPI-SFTP"`
- [ ] **View logs**: `type grid_india_fetcher.log`

## 🎯 **Production Readiness**

### **Final Verification**
- [ ] **Service running** continuously
- [ ] **Data fetching** every 30 minutes
- [ ] **Files uploading** to SFTP server
- [ ] **Manifest files** being created
- [ ] **Logs being written** properly
- [ ] **No errors** in log files
- [ ] **System resources** usage acceptable

### **Monitoring Setup**
- [ ] **Log file monitoring** configured
- [ ] **Service status monitoring** setup
- [ ] **SFTP file verification** process
- [ ] **Error alerting** configured (if needed)

## 🚀 **Go-Live Checklist**

### **Pre-Go-Live**
- [ ] **All tests passed** successfully
- [ ] **Service running** without errors
- [ ] **Data being fetched** and uploaded
- [ ] **Logs being written** properly
- [ ] **System stable** for 24+ hours

### **Go-Live**
- [ ] **Service started** and running
- [ ] **Monitoring active** for first few hours
- [ ] **Data verification** completed
- [ ] **SFTP files** being created correctly
- [ ] **No critical errors** in logs

## 📞 **Support Information**

### **Key Files**
- **Configuration**: `config.json`
- **Logs**: `grid_india_fetcher.log`
- **Service**: `GridIndiaAPI-SFTP`
- **Application**: `main_sftp.py`

### **Support Commands**
```cmd
# Test everything
python test_sftp_connection.py

# Check service
sc query "GridIndiaAPI-SFTP"

# View logs
type grid_india_fetcher.log

# Manage service
manage_service.bat
```

## ✅ **Deployment Complete**

Once all checklist items are completed, your SFTP application will be:

- ✅ **Running continuously** on your whitelisted Windows laptop
- ✅ **Fetching Grid India data** every 30 minutes
- ✅ **Uploading to SFTP server** with timestamps
- ✅ **Creating manifest files** for easy identification
- ✅ **Logging all operations** for monitoring
- ✅ **Running as Windows service** (if installed)
- ✅ **Automatically recovering** from failures

Your application is now ready for production use! 🎉
