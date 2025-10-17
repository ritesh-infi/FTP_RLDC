# Grid India API Data Fetcher - Simple Documentation

## 🎯 **What This Application Does (In Simple Terms)**

Think of this application as an **automatic data collector** that:
1. **Fetches data** from Grid India API every 30 minutes
2. **Saves the data** to files with timestamps
3. **Uploads files** to your SFTP server
4. **Creates backup copies** locally for 4 days
5. **Runs automatically** in the background

## 🔄 **How It Works (Step by Step)**

### **Step 1: Data Collection**
```
Every 30 minutes, the application:
┌─────────────────────────────────────────────────────────────────┐
│ 1. Connects to Grid India API (like a website)                │
│ 2. Asks for the latest utility data                           │
│ 3. Receives the data in JSON format                           │
│ 4. Saves it with a timestamp (like: 20250113_143022)           │
└─────────────────────────────────────────────────────────────────┘
```

### **Step 2: File Creation**
```
The application creates two files:
┌─────────────────────────────────────────────────────────────────┐
│ Main Data File: grid_india_data_20250113_143022.json          │
│ ├── Contains: All the utility data from Grid India             │
│ ├── Timestamp: When it was created                            │
│ └── Metadata: Additional information about the file            │
│                                                                 │
│ Manifest File: latest_file_manifest_20250113_143022.json       │
│ ├── Contains: Information about the latest data file          │
│ ├── Purpose: Helps identify which file is the newest          │
│ └── Status: Shows if upload was successful                     │
└─────────────────────────────────────────────────────────────────┘
```

### **Step 3: Upload to SFTP Server**
```
The application uploads files to your server:
┌─────────────────────────────────────────────────────────────────┐
│ 1. Connects to your SFTP server (103.235.106.243:5793)         │
│ 2. Uploads the main data file                                   │
│ 3. Uploads the manifest file                                    │
│ 4. Cleans up local files (removes them after upload)           │
│ 5. Logs the operation (records what happened)                  │
└─────────────────────────────────────────────────────────────────┘
```

### **Step 4: Backup Creation**
```
The application creates local backups:
┌─────────────────────────────────────────────────────────────────┐
│ 1. Copies the data file to a backup folder                     │
│ 2. Keeps 4 days of backup files                               │
│ 3. Removes files older than 4 days                            │
│ 4. Tracks backup statistics (how many files, size, etc.)      │
└─────────────────────────────────────────────────────────────────┘
```

## 📁 **File Organization (Easy to Understand)**

### **On Your SFTP Server:**
```
103.235.106.243:5793/uploads/
├── grid_india_data_20250113_143022.json    ← Latest data (2:30 PM)
├── latest_file_manifest_20250113_143022.json ← Points to latest
├── grid_india_data_20250113_120015.json    ← Previous data (12:00 PM)
└── latest_file_manifest_20250113_120015.json ← Points to previous
```

### **On Your Windows Laptop:**
```
GridIndiaAPI_SFTP/
├── data_backup/                           ← Backup folder
│   ├── 20250113_143022_grid_india_data_20250113_143022.json
│   ├── 20250113_120015_grid_india_data_20250113_120015.json
│   └── ... (4 days of backups)
├── grid_india_fetcher.log                 ← Activity log
└── config.json                           ← Settings
```

## 🔍 **How to Find the Latest File (Simple Methods)**

### **Method 1: Look for Manifest Files (Easiest)**
```
Find files named: latest_file_manifest_*
These files always point to the latest data file.
```

### **Method 2: Sort by Filename**
```
Files are named with timestamps:
grid_india_data_20250113_143022.json  ← 2:30 PM (newest)
grid_india_data_20250113_120015.json  ← 12:00 PM (older)
grid_india_data_20250113_090030.json  ← 9:00 AM (oldest)
```

### **Method 3: Use the Management Tools**
```
# List all files
python sftp_file_manager.py list

# Download latest file
python sftp_file_manager.py download latest

# Check backup statistics
python backup_manager.py stats
```

## ⚙️ **How the Application Runs (Background Process)**

### **Windows Service (Like a Background App)**
```
┌─────────────────────────────────────────────────────────────────┐
│ The application runs as a Windows service, which means:         │
│                                                                 │
│ ✅ Starts automatically when Windows boots                      │
│ ✅ Runs continuously in the background                          │
│ ✅ Restarts automatically if it crashes                         │
│ ✅ No user interaction required                                 │
│ ✅ Logs all activities for monitoring                          │
└─────────────────────────────────────────────────────────────────┘
```

### **Scheduled Tasks (Automatic Operations)**
```
┌─────────────────────────────────────────────────────────────────┐
│ Every 30 minutes:                                               │
│ ├── Fetch data from Grid India API                             │
│ ├── Create timestamped files                                   │
│ ├── Upload to SFTP server                                      │
│ └── Create local backup                                         │
│                                                                 │
│ Daily at 2:00 AM:                                              │
│ ├── Clean up old backup files                                  │
│ ├── Maintain 4-day retention                                   │
│ └── Log backup statistics                                      │
└─────────────────────────────────────────────────────────────────┘
```

## 🛠️ **How to Manage the Application (Simple Commands)**

### **Check if It's Working**
```cmd
# Check service status
sc query "GridIndiaAPI-SFTP"

# View recent activity
type grid_india_fetcher.log

# Test connections
python test_sftp_connection.py
```

### **Change Settings**
```cmd
# Change how often it fetches data
manage_interval.bat

# Run backup manually
python backup_manager.py

# Check backup statistics
python backup_manager.py stats
```

### **Start/Stop the Application**
```cmd
# Start the service
nssm start "GridIndiaAPI-SFTP"

# Stop the service
nssm stop "GridIndiaAPI-SFTP"

# Restart the service
nssm restart "GridIndiaAPI-SFTP"
```

## 📊 **What You Get (End Results)**

### **Automatic Data Collection**
- **Every 30 minutes**: Fresh data from Grid India API
- **Timestamped files**: Easy to identify when data was collected
- **SFTP uploads**: Files automatically uploaded to your server
- **Local backups**: 4 days of backup data on your laptop

### **Easy File Management**
- **Manifest files**: Always point to the latest data
- **Timestamped names**: Files named with date and time
- **Management tools**: Easy commands to list, download, and manage files

### **Reliable Operation**
- **Automatic startup**: Starts when Windows boots
- **Error recovery**: Restarts automatically if it crashes
- **Comprehensive logging**: Records all activities
- **Backup system**: 4-day data retention

## 🚨 **What to Do If Something Goes Wrong (Simple Troubleshooting)**

### **Check if the Service is Running**
```cmd
sc query "GridIndiaAPI-SFTP"
```
Should show: `STATE: 4 RUNNING`

### **Check the Logs**
```cmd
type grid_india_fetcher.log
```
Look for error messages or successful operations.

### **Test the Connections**
```cmd
python test_sftp_connection.py
```
This will test both API and SFTP connections.

### **Restart the Service**
```cmd
nssm restart "GridIndiaAPI-SFTP"
```
This will restart the application.

## 🎯 **Summary (What This Application Does)**

**In simple terms, this application is like an automatic data collector that:**

1. **Fetches data** from Grid India API every 30 minutes
2. **Saves the data** to files with timestamps
3. **Uploads files** to your SFTP server
4. **Creates backup copies** locally for 4 days
5. **Runs automatically** in the background
6. **Handles errors** and recovers automatically
7. **Logs everything** for monitoring

**You don't need to do anything after setup - it runs automatically!** 🎉
