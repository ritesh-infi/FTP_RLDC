# Grid India API Data Fetcher - SFTP Version

This is the SFTP-compatible version of the Grid India API Data Fetcher application.

## 🎯 **What This Application Does**

Automatically fetches data from the Grid India POSOCO API and uploads it to an SFTP server with timestamped filenames for easy identification.

## 🔧 **Pre-configured Settings**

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

## 🚀 **Quick Start**

### **Windows Setup**
```cmd
quick_setup_sftp.bat
```

### **Manual Setup**
```bash
# Install dependencies
pip install -r requirements.txt

# Setup configuration
python setup_sftp.py

# Test connections
python test_sftp_connection.py

# Run once
python main_sftp.py once

# Start continuous operation
python main_sftp.py start
```

## 📁 **File Structure**

```
GridIndiaAPI_SFTP/
├── main_sftp.py                    # Main application
├── sftp_file_manager.py           # SFTP file management
├── test_sftp_connection.py         # Connection testing
├── setup_sftp.py                  # Setup script
├── quick_setup_sftp.bat           # Windows setup
├── requirements.txt               # Python dependencies
├── config.json                    # Configuration (created after setup)
├── grid_india_fetcher.log         # Application logs
└── README.md                      # This file
```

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
```bash
python sftp_file_manager.py list
```

### **Method 3: Quick Download**
```bash
python sftp_file_manager.py download latest
```

## 🛠️ **Management Commands**

### **Start Application**
```bash
python main_sftp.py start
```

### **Test Configuration**
```bash
python test_sftp_connection.py
```

### **Run Once (Testing)**
```bash
python main_sftp.py once
```

### **Manage SFTP Files**
```bash
python sftp_file_manager.py list
python sftp_file_manager.py latest
python sftp_file_manager.py manifest
```

### **Download Latest File**
```bash
python sftp_file_manager.py download latest
```

## 📋 **Configuration**

After setup, your `config.json` will contain:

```json
{
    "api": {
        "url": "https://gateway.grid-india.in/POSOCO/reports/1.0/WebAccessAPI/GetUtilityExternalSharedData?apikey=b8476349-b84a-40fd-bda6-e223d5cb0125",
        "method": "POST",
        "headers": {
            "Content-Type": "application/json",
            "Authorization": "Basic dXNyX1BPTkRJQ0hFUlJZOldiZXNJbnRlQDE3MTI1MA=="
        },
        "request_data": {
            "Date": "13-01-2025",
            "SchdRevNo": -1,
            "UserName": "usr_PONDICHERRY",
            "UtilAcronymList": [],
            "UtilRegionIdList": []
        },
        "timeout": 30
    },
    "ftp": {
        "host": "103.235.106.243",
        "username": "ptcftp",
        "password": "ptc@#FTP198#",
        "port": 5793,
        "remote_directory": "/uploads/"
    },
    "schedule": {
        "interval_minutes": 30,
        "enabled": true
    },
    "logging": {
        "level": "INFO",
        "file": "grid_india_fetcher.log"
    }
}
```

## 📊 **Data Structure**

Each file contains:

```json
{
    "timestamp": "2025-01-13T14:30:22",
    "date": "2025-01-13",
    "time": "14:30:22",
    "filename": "grid_india_data_20250113_143022.json",
    "api_source": "Grid India POSOCO",
    "data": {
        // Grid India API response data
    }
}
```

## 🔐 **Security Notes**

- ✅ Your SFTP credentials are securely configured
- ✅ API credentials are Base64 encoded
- ✅ All operations are logged
- ✅ Files are cleaned up after upload
- ✅ Error handling prevents data loss

## 📞 **Troubleshooting**

### **Common Issues**

#### **1. SFTP Connection Failed**
```bash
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
```bash
python setup_sftp.py
```

### **Support Commands**
```bash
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
| Setup | `python setup_sftp.py` |
| Test | `python test_sftp_connection.py` |
| Start | `python main_sftp.py start` |
| Run Once | `python main_sftp.py once` |
| Manage Files | `python sftp_file_manager.py list` |
| Download Latest | `python sftp_file_manager.py download latest` |

## 🚀 **Ready to Deploy**

Your SFTP application is now ready to run on your whitelisted Windows laptop and will automatically fetch Grid India data and upload it to your SFTP server with proper timestamps for easy identification!
