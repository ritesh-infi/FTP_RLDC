# Grid India API Data Fetcher - SFTP Setup Guide

## 🎯 **Complete Setup Guide for SFTP Version**

This guide will help you set up and deploy the SFTP version of the Grid India API Data Fetcher on your whitelisted Windows laptop.

## 📁 **What's in This Folder**

```
GridIndiaAPI_SFTP/
├── main_sftp.py                    # Main SFTP application
├── sftp_file_manager.py           # SFTP file management tools
├── test_sftp_connection.py         # Connection testing
├── setup_sftp.py                  # Configuration setup
├── quick_setup_sftp.bat           # Windows one-click setup
├── startup_windows_sftp.bat       # Windows startup script
├── requirements.txt               # Python dependencies
├── README.md                      # Application documentation
└── SETUP_GUIDE.md                # This setup guide
```

## 🚀 **Quick Setup (Windows)**

### **Step 1: One-Click Setup**
```cmd
quick_setup_sftp.bat
```

This will:
- Install Python dependencies
- Configure with your SFTP credentials
- Test connections
- Set up the application

### **Step 2: Start Application**
```cmd
startup_windows_sftp.bat
```

## 🔧 **Manual Setup (Step by Step)**

### **Step 1: Install Dependencies**
```cmd
pip install -r requirements.txt
```

### **Step 2: Configure Application**
```cmd
python setup_sftp.py
```

### **Step 3: Test Connections**
```cmd
python test_sftp_connection.py
```

### **Step 4: Test Single Run**
```cmd
python main_sftp.py once
```

### **Step 5: Start Continuous Operation**
```cmd
python main_sftp.py start
```

## 🔍 **Testing Your Setup**

### **Test 1: Basic Setup**
```cmd
python setup_sftp.py
```

### **Test 2: Connection Test**
```cmd
python test_sftp_connection.py
```

### **Test 3: Single Run**
```cmd
python main_sftp.py once
```

### **Test 4: File Management**
```cmd
python sftp_file_manager.py list
```

## 📊 **Expected Test Results**

### **✅ Successful Test Output:**
```
Grid India API Data Fetcher - SFTP Connection Test
============================================================

🔍 Testing Grid India API connection...

✅ Grid India API connection successful!
📊 Response type: <class 'dict'>
📋 Response keys: ['data', 'status', 'message']

🔍 Testing SFTP connection to your server...

📡 Connecting to: 103.235.106.243:5793
👤 Username: ptcftp
📁 Remote Directory: /uploads/

🔄 Attempting SFTP connection...
✅ SSH connection successful!
🔄 Opening SFTP session...
✅ SFTP session opened successfully!
🔄 Testing directory access...
✅ Successfully accessed directory: /uploads/
🔄 Testing file listing...
✅ Directory listing successful! Found 3 items:
   - grid_india_data_20250113_143022.json
   - latest_file_manifest_20250113_143022.json
   - test_sftp_connection.txt
🔄 Testing file upload...
✅ Test file uploaded successfully: test_sftp_connection.txt
✅ Test file cleaned up: test_sftp_connection.txt

🎉 SFTP connection test completed successfully!

============================================================
Test Summary
============================================================
Grid India API: ✅ PASS
SFTP Server: ✅ PASS

🎉 All tests passed! Your application is ready to run!
```

## 🛠️ **Management Commands**

### **Start Application**
```cmd
startup_windows_sftp.bat
```

### **Test Configuration**
```cmd
python test_sftp_connection.py
```

### **Run Once (Testing)**
```cmd
python main_sftp.py once
```

### **Manage SFTP Files**
```cmd
python sftp_file_manager.py list
python sftp_file_manager.py latest
python sftp_file_manager.py manifest
```

### **Download Latest File**
```cmd
python sftp_file_manager.py download latest
```

## 📋 **Configuration Details**

Your application is pre-configured with:

### **Grid India API**
- **URL**: `https://gateway.grid-india.in/POSOCO/reports/1.0/WebAccessAPI/GetUtilityExternalSharedData`
- **API Key**: `b8476349-b84a-40fd-bda6-e223d5cb0125`
- **Username**: `usr_PONDICHERRY`
- **Authentication**: Basic Auth (encoded)

### **SFTP Server**
- **Host**: `103.235.106.243`
- **Port**: `5793`
- **Username**: `ptcftp`
- **Password**: `ptc@#FTP198#`
- **Directory**: `/uploads/`

## 🔄 **How It Works**

1. **Application runs** every 30 minutes (configurable)
2. **Fetches data** from Grid India API using your whitelisted IP
3. **Saves as JSON** with timestamp: `grid_india_data_YYYYMMDD_HHMMSS.json`
4. **Uploads to SFTP** server at `103.235.106.243:5793`
5. **Creates manifest** file for easy identification
6. **Cleans up** local files after successful upload
7. **Logs everything** for monitoring

## 📊 **File Naming Convention**

### **Data Files**
- **Format**: `grid_india_data_YYYYMMDD_HHMMSS.json`
- **Example**: `grid_india_data_20250113_143022.json`

### **Manifest Files**
- **Format**: `latest_file_manifest_YYYYMMDD_HHMMSS.json`
- **Example**: `latest_file_manifest_20250113_143022.json`

## 🔍 **Identifying Latest Files**

### **Method 1: Manifest Files (Recommended)**
Look for `latest_file_manifest_*` files - they always point to the latest data file.

### **Method 2: Interactive Tool**
```cmd
python sftp_file_manager.py list
```

### **Method 3: Quick Download**
```cmd
python sftp_file_manager.py download latest
```

## 🚨 **Troubleshooting**

### **Common Issues**

#### **1. SFTP Connection Failed**
```cmd
python test_sftp_connection.py
```
- Check if server is running
- Verify credentials
- Check firewall settings

#### **2. API Connection Failed**
- Verify your IP is whitelisted
- Check internet connection
- Verify API credentials

#### **3. Configuration Issues**
```cmd
python setup_sftp.py
```

### **Support Commands**
```cmd
# Test everything
python test_sftp_connection.py

# Show configuration
python -c "import json; print(json.dumps(json.load(open('config.json')), indent=2))"

# Test API only
python -c "from main_sftp import APIDataFetcher; app = APIDataFetcher(); print('API Test:', 'SUCCESS' if app.fetch_api_data() else 'FAILED')"

# Test SFTP only
python sftp_file_manager.py list
```

## 🎯 **Quick Reference**

| Task | Command |
|------|---------|
| Setup | `quick_setup_sftp.bat` |
| Test | `python test_sftp_connection.py` |
| Start | `startup_windows_sftp.bat` |
| Run Once | `python main_sftp.py once` |
| Manage Files | `python sftp_file_manager.py list` |
| Download Latest | `python sftp_file_manager.py download latest` |

## 🚀 **Ready for Production**

Your SFTP application is now ready to run on your whitelisted Windows laptop and will automatically fetch Grid India data and upload it to your SFTP server with proper timestamps for easy identification!

## 📞 **Support**

If you encounter any issues:
1. Check the log file: `grid_india_fetcher.log`
2. Run the connection test: `python test_sftp_connection.py`
3. Verify your configuration: `python setup_sftp.py`
4. Check the troubleshooting section above
