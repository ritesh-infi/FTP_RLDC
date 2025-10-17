# Grid India API Data Fetcher - Visual Diagram

## 🎯 **Complete System Overview**

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│                           GRID INDIA API DATA FETCHER                          │
│                              Visual System Diagram                              │
└─────────────────────────────────────────────────────────────────────────────────┘

    ┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
    │   Grid India    │    │   Windows       │    │   SFTP Server   │    │   Local Backup  │
    │   API Server    │    │   Laptop        │    │   (Your Server)  │    │   (4 Days)      │
    │                 │    │   (Whitelisted) │    │                 │    │                 │
    └─────────────────┘    └─────────────────┘    └─────────────────┘    └─────────────────┘
             │                        │                        │                        │
             │                        │                        │                        │
             ▼                        ▼                        ▼                        ▼
    ┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
    │ 1. API Request  │    │ 2. Data         │    │ 3. File Upload  │    │ 4. Backup       │
    │    Every 30 min │    │    Processing   │    │    with Timestamp│    │    Creation     │
    │                 │    │                 │    │                 │    │                 │
    └─────────────────┘    └─────────────────┘    └─────────────────┘    └─────────────────┘
             │                        │                        │                        │
             │                        │                        │                        │
             ▼                        ▼                        ▼                        ▼
    ┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
    │ • Grid India    │    │ • JSON          │    │ • grid_india_   │    │ • data_backup/  │
    │   POSOCO API    │    │   Conversion    │    │   data_YYYYMMDD │    │   folder        │
    │ • Authentication│    │ • Timestamp     │    │   _HHMMSS.json  │    │ • 4-day         │
    │ • JSON Response │    │ • Metadata      │    │ • latest_file_  │    │   retention     │
    │                 │    │   Addition      │    │   manifest_*.json│   │ • Automatic     │
    │                 │    │                 │    │                 │    │   cleanup       │
    └─────────────────┘    └─────────────────┘    └─────────────────┘    └─────────────────┘
```

## 🔄 **Data Flow Process (Step by Step)**

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│                              DATA FLOW PROCESS                                  │
└─────────────────────────────────────────────────────────────────────────────────┘

    ┌─────────────┐    ┌─────────────┐    ┌─────────────┐    ┌─────────────┐
    │   Start     │───▶│   Wait      │───▶│   Fetch     │───▶│   Process    │
    │ Application │    │   30 min    │    │   Data      │    │   Data      │
    └─────────────┘    └─────────────┘    └─────────────┘    └─────────────┘
                                                              │
                                                              ▼
    ┌─────────────┐    ┌─────────────┐    ┌─────────────┐    ┌─────────────┐
    │   Backup    │◀───│   Upload    │◀───│   Create    │◀───│   Save      │
    │   Data      │    │   to SFTP   │    │   Manifest  │    │   to File   │
    └─────────────┘    └─────────────┘    └─────────────┘    └─────────────┘
           │
           ▼
    ┌─────────────┐
    │   Cleanup   │
    │   Old Files │
    └─────────────┘
```

## 📁 **File Structure (What Files Are Created)**

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│                              FILE STRUCTURE                                    │
└─────────────────────────────────────────────────────────────────────────────────┘

SFTP Server (103.235.106.243:5793/uploads/)
├── grid_india_data_20250113_143022.json    ← Latest data (2:30 PM)
├── latest_file_manifest_20250113_143022.json ← Points to latest
├── grid_india_data_20250113_120015.json    ← Previous data (12:00 PM)
├── latest_file_manifest_20250113_120015.json ← Points to previous
├── grid_india_data_20250113_090030.json    ← Older data (9:00 AM)
└── latest_file_manifest_20250113_090030.json ← Points to older

Windows Laptop (GridIndiaAPI_SFTP/)
├── data_backup/                           ← Backup folder
│   ├── 20250113_143022_grid_india_data_20250113_143022.json
│   ├── 20250113_120015_grid_india_data_20250113_120015.json
│   ├── 20250112_180030_grid_india_data_20250112_180030.json
│   └── ... (4 days of backups)
├── grid_india_fetcher.log                 ← Activity log
├── config.json                           ← Settings
└── main_sftp_with_backup.py             ← Main application
```

## 🔍 **How to Find Latest Files (Visual Guide)**

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│                        FINDING LATEST FILES                                    │
└─────────────────────────────────────────────────────────────────────────────────┘

Method 1: Look for Manifest Files (Easiest)
┌─────────────────────────────────────────────────────────────────────────────────┐
│ Find files named: latest_file_manifest_*                                       │
│ These files always point to the latest data file.                              │
│                                                                                 │
│ Example:                                                                        │
│ latest_file_manifest_20250113_143022.json                                      │
│ ├── latest_file: "grid_india_data_20250113_143022.json"                        │
│ ├── upload_timestamp: "2025-01-13T14:30:22"                                    │
│ └── status: "uploaded"                                                         │
└─────────────────────────────────────────────────────────────────────────────────┘

Method 2: Sort by Filename (Timestamp)
┌─────────────────────────────────────────────────────────────────────────────────┐
│ Files are named with timestamps:                                               │
│                                                                                 │
│ grid_india_data_20250113_143022.json  ← 2:30 PM (newest)                       │
│ grid_india_data_20250113_120015.json  ← 12:00 PM (older)                       │
│ grid_india_data_20250113_090030.json  ← 9:00 AM (oldest)                       │
│                                                                                 │
│ Higher timestamp = Newer file                                                   │
└─────────────────────────────────────────────────────────────────────────────────┘
```

## ⚙️ **System Components (What Each Part Does)**

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│                            SYSTEM COMPONENTS                                   │
└─────────────────────────────────────────────────────────────────────────────────┘

┌─────────────┐    ┌─────────────┐    ┌─────────────┐    ┌─────────────┐
│   Windows   │    │   Python    │    │   SFTP      │    │   Backup    │
│   Service   │    │   Scripts   │    │   Client    │    │   Manager   │
│             │    │             │    │             │    │             │
│ • Auto-start│    │ • API calls │    │ • SSH conn  │    │ • 4-day     │
│ • Scheduling│    │ • JSON proc │    │ • File xfer │    │   retention │
│ • Recovery  │    │ • Logging   │    │ • Manifest  │    │ • Cleanup   │
│ • Background│    │ • Error hdl │    │ • Timestamp │    │ • Stats     │
└─────────────┘    └─────────────┘    └─────────────┘    └─────────────┘
       │                   │                   │                   │
       └───────────────────┼───────────────────┼───────────────────┘
                           │                   │
                           ▼                   ▼
┌─────────────────────────────────────────────────────────────────────────────────┐
│                    EXTERNAL SYSTEMS                                            │
├─────────────────────────────────────────────────────────────────────────────────┤
│ • Grid India API Server (Whitelisted IP)                                      │
│ • SFTP Server (103.235.106.243:5793)                                          │
│ • Windows Task Scheduler (Backup tasks)                                       │
│ • Windows Event Log (Service events)                                          │
└─────────────────────────────────────────────────────────────────────────────────┘
```

## 🚨 **Error Handling (What Happens When Things Go Wrong)**

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│                            ERROR HANDLING                                     │
└─────────────────────────────────────────────────────────────────────────────────┘

┌─────────────┐    ┌─────────────┐    ┌─────────────┐    ┌─────────────┐
│   API       │    │   SFTP      │    │   Backup    │    │   Service    │
│   Errors    │    │   Errors    │    │   Errors    │    │   Errors    │
│             │    │             │    │             │    │             │
│ • Retry     │    │ • Retry     │    │ • Retry     │    │ • Restart    │
│ • Log error │    │ • Log error │    │ • Log error │    │ • Log error │
│ • Continue  │    │ • Keep file │    │ • Continue  │    │ • Alert      │
│ • Alert     │    │ • Continue  │    │ • Continue  │    │ • Continue  │
└─────────────┘    └─────────────┘    └─────────────┘    └─────────────┘
```

## 🎯 **Key Benefits (What You Get)**

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│                              KEY BENEFITS                                      │
└─────────────────────────────────────────────────────────────────────────────────┘

✅ AUTOMATIC OPERATION
   • Runs continuously in the background
   • No manual intervention required
   • Starts automatically when Windows boots

✅ RELIABLE DATA COLLECTION
   • Fetches data every 30 minutes
   • Handles errors and retries automatically
   • Comprehensive logging for monitoring

✅ EASY FILE MANAGEMENT
   • Timestamped filenames for easy identification
   • Manifest files point to latest data
   • Management tools for easy file operations

✅ DATA BACKUP & RETENTION
   • 4-day local backup system
   • Automatic cleanup of old files
   • Backup statistics and monitoring

✅ FLEXIBLE CONFIGURATION
   • Easy interval changes
   • Configurable settings
   • Service management tools
```

## 🛠️ **Management Commands (Simple Commands to Use)**

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│                            MANAGEMENT COMMANDS                                  │
└─────────────────────────────────────────────────────────────────────────────────┘

Service Management:
┌─────────────────────────────────────────────────────────────────────────────────┐
│ sc query "GridIndiaAPI-SFTP"          ← Check if service is running            │
│ nssm start "GridIndiaAPI-SFTP"       ← Start the service                      │
│ nssm stop "GridIndiaAPI-SFTP"        ← Stop the service                       │
│ nssm restart "GridIndiaAPI-SFTP"     ← Restart the service                     │
└─────────────────────────────────────────────────────────────────────────────────┘

File Management:
┌─────────────────────────────────────────────────────────────────────────────────┐
│ python sftp_file_manager.py list     ← List all files on SFTP server          │
│ python sftp_file_manager.py download latest ← Download latest file            │
│ python backup_manager.py stats       ← Check backup statistics                 │
│ python backup_manager.py cleanup     ← Clean up old backup files               │
└─────────────────────────────────────────────────────────────────────────────────┘

Configuration:
┌─────────────────────────────────────────────────────────────────────────────────┐
│ manage_interval.bat                 ← Change data fetching interval            │
│ python test_sftp_connection.py     ← Test API and SFTP connections            │
│ type grid_india_fetcher.log        ← View activity log                        │
└─────────────────────────────────────────────────────────────────────────────────┘
```

This visual diagram shows the complete system in an easy-to-understand format! 🎉
