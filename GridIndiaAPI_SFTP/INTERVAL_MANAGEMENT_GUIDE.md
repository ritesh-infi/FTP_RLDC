# Grid India API Data Fetcher - Interval Management Guide

## 🎯 **How to Change Data Fetching Interval**

This guide explains all the ways to change the data fetching interval for your Grid India API application.

## 🔧 **Method 1: Interactive Menu (Easiest)**

### **Step 1: Open Interval Manager**
```cmd
manage_interval.bat
```

### **Step 2: Choose Your Interval**
The menu will show you options like:
- 5 minutes (very frequent)
- 15 minutes (high frequency)
- 30 minutes (default)
- 60 minutes (hourly)
- 120 minutes (every 2 hours)
- 240 minutes (every 4 hours)
- 480 minutes (every 8 hours)
- 1440 minutes (daily)
- Custom interval

### **Step 3: Restart Service**
After changing the interval, restart the service to apply changes.

## 🔧 **Method 2: Command Line (Quick)**

### **Show Current Interval**
```cmd
python change_interval.py show
```

### **Change Interval**
```cmd
# Change to 60 minutes
python change_interval.py change 60

# Change to 15 minutes
python change_interval.py change 15

# Change to daily (1440 minutes)
python change_interval.py change 1440
```

### **Show Examples**
```cmd
python change_interval.py examples
```

## 🔧 **Method 3: Edit Configuration File (Manual)**

### **Step 1: Open config.json**
Edit the `config.json` file in your application folder.

### **Step 2: Change Interval**
Find this section:
```json
{
    "schedule": {
        "interval_minutes": 30,    // Change this number
        "enabled": true
    }
}
```

### **Step 3: Save and Restart**
Save the file and restart the service.

## 🔧 **Method 4: Direct Service Management**

### **Stop Service**
```cmd
nssm stop "GridIndiaAPI-SFTP"
```

### **Edit Configuration**
Edit `config.json` file manually.

### **Start Service**
```cmd
nssm start "GridIndiaAPI-SFTP"
```

## 📊 **Common Interval Examples**

| Interval | Use Case | Description |
|----------|----------|-------------|
| 5 minutes | Testing | Very frequent for testing |
| 15 minutes | High frequency | Frequent data updates |
| 30 minutes | Default | Balanced frequency |
| 60 minutes | Hourly | Standard hourly updates |
| 120 minutes | Every 2 hours | Moderate frequency |
| 240 minutes | Every 4 hours | Low frequency |
| 480 minutes | Every 8 hours | Very low frequency |
| 1440 minutes | Daily | Once per day |

## 🛠️ **Step-by-Step Process**

### **Step 1: Check Current Settings**
```cmd
python change_interval.py show
```

### **Step 2: Change Interval**
```cmd
# Example: Change to 60 minutes
python change_interval.py change 60
```

### **Step 3: Restart Service**
```cmd
nssm restart "GridIndiaAPI-SFTP"
```

### **Step 4: Verify Changes**
```cmd
# Check service status
sc query "GridIndiaAPI-SFTP"

# Check logs
type grid_india_fetcher.log
```

## 🔍 **Verification Commands**

### **Check Service Status**
```cmd
sc query "GridIndiaAPI-SFTP"
```

### **View Application Logs**
```cmd
type grid_india_fetcher.log
```

### **Check Configuration**
```cmd
python -c "import json; print(json.dumps(json.load(open('config.json')), indent=2))"
```

## 🚨 **Troubleshooting**

### **Common Issues**

#### **1. Service Won't Restart**
```cmd
# Stop service first
nssm stop "GridIndiaAPI-SFTP"

# Wait a moment
timeout /t 5

# Start service
nssm start "GridIndiaAPI-SFTP"
```

#### **2. Configuration Not Applied**
```cmd
# Check if service is running
sc query "GridIndiaAPI-SFTP"

# Check configuration file
python change_interval.py show

# Restart service
nssm restart "GridIndiaAPI-SFTP"
```

#### **3. Invalid Interval**
```cmd
# Check current interval
python change_interval.py show

# Set valid interval (minimum 1 minute)
python change_interval.py change 30
```

## 📋 **Quick Reference**

| Task | Command |
|------|---------|
| Show current interval | `python change_interval.py show` |
| Change to 60 minutes | `python change_interval.py change 60` |
| Change to daily | `python change_interval.py change 1440` |
| Interactive menu | `manage_interval.bat` |
| Restart service | `nssm restart "GridIndiaAPI-SFTP"` |
| Check status | `sc query "GridIndiaAPI-SFTP"` |
| View logs | `type grid_india_fetcher.log` |

## 🎯 **Best Practices**

### **Recommended Intervals**
- **Testing**: 5-15 minutes
- **Production**: 30-60 minutes
- **Low frequency**: 120-240 minutes
- **Daily**: 1440 minutes

### **Considerations**
- **API Rate Limits**: Don't set too frequent
- **Data Freshness**: Balance between frequency and system load
- **Network Load**: Consider your network capacity
- **Storage**: More frequent = more files

### **Monitoring**
- **Check logs** after changing interval
- **Verify service** is running
- **Monitor data** fetching frequency
- **Check SFTP uploads** are working

## 🚀 **Ready to Change Interval**

You now have multiple ways to change the data fetching interval:

1. **Interactive Menu**: `manage_interval.bat` (easiest)
2. **Command Line**: `python change_interval.py change <minutes>`
3. **Manual Edit**: Edit `config.json` file
4. **Service Management**: Stop, edit, start

Choose the method that works best for you! 🎉
