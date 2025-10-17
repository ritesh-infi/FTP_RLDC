# Grid India API Data Fetcher - Data Flow Diagram

## 🔄 **Complete Data Flow Process**

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│                           GRID INDIA API DATA FETCHER                          │
│                              Data Flow Diagram                                  │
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

## 📊 **Detailed Data Flow Steps**

### **Step 1: API Data Fetching**
```
Grid India API Server
        │
        ▼
┌─────────────────────────────────────────────────────────────────┐
│ 1.1. Application starts (every 30 minutes)                     │
│ 1.2. Connects to Grid India API                                 │
│ 1.3. Sends POST request with current date                       │
│ 1.4. Receives JSON response with utility data                   │
│ 1.5. Validates and processes response                           │
└─────────────────────────────────────────────────────────────────┘
```

### **Step 2: Data Processing**
```
Windows Laptop
        │
        ▼
┌─────────────────────────────────────────────────────────────────┐
│ 2.1. Creates timestamp: YYYYMMDD_HHMMSS                        │
│ 2.2. Adds metadata: timestamp, date, time, filename             │
│ 2.3. Wraps API data in JSON structure                           │
│ 2.4. Saves to local file: grid_india_data_YYYYMMDD_HHMMSS.json │
│ 2.5. Logs operation to grid_india_fetcher.log                  │
└─────────────────────────────────────────────────────────────────┘
```

### **Step 3: SFTP Upload**
```
SFTP Server (103.235.106.243:5793)
        │
        ▼
┌─────────────────────────────────────────────────────────────────┐
│ 3.1. Connects to SFTP server via SSH                           │
│ 3.2. Uploads main data file to /uploads/ directory             │
│ 3.3. Creates manifest file: latest_file_manifest_YYYYMMDD.json │
│ 3.4. Uploads manifest file to SFTP server                      │
│ 3.5. Cleans up local files after successful upload             │
│ 3.6. Logs upload operation                                     │
└─────────────────────────────────────────────────────────────────┘
```

### **Step 4: Backup Creation**
```
Local Backup System
        │
        ▼
┌─────────────────────────────────────────────────────────────────┐
│ 4.1. Creates data_backup/ directory (if not exists)            │
│ 4.2. Copies current data file to backup with timestamp          │
│ 4.3. Maintains 4-day retention policy                          │
│ 4.4. Removes files older than 4 days                           │
│ 4.5. Logs backup operation                                     │
└─────────────────────────────────────────────────────────────────┘
```

## 🔄 **Continuous Operation Flow**

```
┌─────────────────────────────────────────────────────────────────┐
│                    CONTINUOUS OPERATION CYCLE                   │
└─────────────────────────────────────────────────────────────────┘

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

## 📁 **File Structure Flow**

### **Input Files**
```
Grid India API Response
└── JSON data with utility information
    ├── Date: "13-10-2025"
    ├── SchdRevNo: -1
    ├── UserName: "usr_PONDICHERRY"
    └── Utility data...
```

### **Processing Files**
```
Windows Laptop
├── grid_india_data_20250113_143022.json
│   ├── timestamp: "2025-01-13T14:30:22"
│   ├── date: "2025-01-13"
│   ├── time: "14:30:22"
│   ├── filename: "grid_india_data_20250113_143022.json"
│   ├── api_source: "Grid India POSOCO"
│   └── data: {API response}
└── latest_file_manifest_20250113_143022.json
    ├── latest_file: "grid_india_data_20250113_143022.json"
    ├── upload_timestamp: "2025-01-13T14:30:22"
    ├── upload_date: "2025-01-13"
    ├── upload_time: "14:30:22"
    ├── api_source: "Grid India POSOCO"
    ├── file_size_bytes: 15420
    └── status: "uploaded"
```

### **Output Files**
```
SFTP Server (103.235.106.243:5793/uploads/)
├── grid_india_data_20250113_143022.json    ← Latest data
├── latest_file_manifest_20250113_143022.json ← Points to latest
├── grid_india_data_20250113_120015.json    ← Previous data
└── latest_file_manifest_20250113_120015.json ← Previous manifest

Local Backup (data_backup/)
├── 20250113_143022_grid_india_data_20250113_143022.json
├── 20250113_120015_grid_india_data_20250113_120015.json
├── 20250112_180030_grid_india_data_20250112_180030.json
└── ... (4 days of backups)
```

## 🔍 **Data Identification Flow**

### **Finding Latest Files**
```
┌─────────────────────────────────────────────────────────────────┐
│                    FILE IDENTIFICATION METHODS                  │
└─────────────────────────────────────────────────────────────────┘

Method 1: Manifest Files (Recommended)
┌─────────────┐    ┌─────────────┐    ┌─────────────┐
│   Look for  │───▶│   Parse     │───▶│   Get       │
│   latest_   │    │   JSON      │    │   latest    │
│   file_     │    │   content   │    │   filename  │
│   manifest_ │    │             │    │             │
└─────────────┘    └─────────────┘    └─────────────┘

Method 2: Filename Sorting
┌─────────────┐    ┌─────────────┐    ┌─────────────┐
│   List all  │───▶│   Sort by   │───▶│   Get       │
│   files     │    │   filename  │    │   newest    │
│   matching  │    │   (timestamp)│   │   file      │
│   pattern   │    │             │    │             │
└─────────────┘    └─────────────┘    └─────────────┘
```

## ⚙️ **System Components Flow**

```
┌─────────────────────────────────────────────────────────────────┐
│                        SYSTEM COMPONENTS                       │
└─────────────────────────────────────────────────────────────────┘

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
┌─────────────────────────────────────────────────────────────────┐
│                    EXTERNAL SYSTEMS                            │
├─────────────────────────────────────────────────────────────────┤
│ • Grid India API Server (Whitelisted IP)                      │
│ • SFTP Server (103.235.106.243:5793)                          │
│ • Windows Task Scheduler (Backup tasks)                       │
│ • Windows Event Log (Service events)                          │
└─────────────────────────────────────────────────────────────────┘
```

## 🎯 **Key Data Flow Points**

### **1. Data Entry Point**
- **Grid India API** provides utility data
- **Whitelisted IP** required for access
- **Authentication** via API key and credentials

### **2. Data Processing Point**
- **Windows Laptop** processes and enriches data
- **Timestamping** for easy identification
- **Metadata addition** for tracking

### **3. Data Storage Points**
- **SFTP Server** for primary storage
- **Local Backup** for redundancy
- **Manifest Files** for easy identification

### **4. Data Retrieval Points**
- **SFTP Server** for latest files
- **Local Backup** for historical data
- **Manifest Files** for quick identification

## 🔄 **Error Handling Flow**

```
┌─────────────────────────────────────────────────────────────────┐
│                        ERROR HANDLING                          │
└─────────────────────────────────────────────────────────────────┘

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

This data flow diagram shows the complete process from data fetching to storage and backup, making it easy to understand how the system works.
