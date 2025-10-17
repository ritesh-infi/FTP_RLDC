#!/usr/bin/env python3
"""
Quick Setup Script with SFTP Credentials
Sets up the application with your specific SFTP credentials.
"""

import json
import base64
from datetime import datetime

def create_complete_config():
    """Create complete configuration with your SFTP credentials."""
    
    # Get current date for the API request
    current_date = datetime.now().strftime("%d-%m-%Y")
    
    # Base64 encode the username:password for Basic Auth
    username = "usr_PONDICHERRY"
    password = "WbesInte@171250"
    credentials = f"{username}:{password}"
    encoded_credentials = base64.b64encode(credentials.encode()).decode()
    
    config = {
        "api": {
            "url": "https://gateway.grid-india.in/POSOCO/reports/1.0/WebAccessAPI/GetUtilityExternalSharedData?apikey=b8476349-b84a-40fd-bda6-e223d5cb0125",
            "method": "POST",
            "headers": {
                "Content-Type": "application/json",
                "Authorization": f"Basic {encoded_credentials}"
            },
            "request_data": {
                "Date": current_date,
                "SchdRevNo": -1,
                "UserName": username,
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
            "enabled": True
        },
        "logging": {
            "level": "INFO",
            "file": "grid_india_fetcher.log"
        }
    }
    
    return config

def main():
    """Main setup function."""
    print("=" * 60)
    print("Grid India API Data Fetcher - SFTP Setup")
    print("=" * 60)
    print()
    
    print("🔧 Creating configuration with your SFTP credentials...")
    
    # Create configuration
    config = create_complete_config()
    
    # Save configuration
    with open("config.json", 'w') as f:
        json.dump(config, f, indent=4)
    
    print("✅ Configuration file created: config.json")
    print()
    
    # Show configuration details
    print("📋 Configuration Details:")
    print(f"   API URL: {config['api']['url']}")
    print(f"   API Method: {config['api']['method']}")
    print(f"   API Username: {config['api']['request_data']['UserName']}")
    print(f"   API Date: {config['api']['request_data']['Date']}")
    print(f"   SFTP Host: {config['ftp']['host']}")
    print(f"   SFTP Port: {config['ftp']['port']}")
    print(f"   SFTP Username: {config['ftp']['username']}")
    print(f"   SFTP Directory: {config['ftp']['remote_directory']}")
    print(f"   Schedule: Every {config['schedule']['interval_minutes']} minutes")
    print()
    
    print("🎉 Setup completed successfully!")
    print()
    print("To start the application:")
    print("  python main_sftp.py start")
    print()
    print("To run once for testing:")
    print("  python main_sftp.py once")
    print()
    print("To test the configuration:")
    print("  python test_sftp_connection.py")
    print()
    print("To manage SFTP files:")
    print("  python sftp_file_manager.py list")
    print()

if __name__ == "__main__":
    main()
