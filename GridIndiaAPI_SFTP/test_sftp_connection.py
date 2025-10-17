#!/usr/bin/env python3
"""
Test SFTP Connection
Tests the connection to your SFTP server.
"""

import json
import paramiko
import sys
import os

def test_sftp_connection():
    """Test connection to your SFTP server."""
    print("🔍 Testing SFTP connection to your server...")
    print()
    
    # Your SFTP credentials
    sftp_config = {
        "host": "103.235.106.243",
        "username": "ptcftp",
        "password": "ptc@#FTP198#",
        "port": 5793,
        "remote_directory": "/uploads/"
    }
    
    print(f"📡 Connecting to: {sftp_config['host']}:{sftp_config['port']}")
    print(f"👤 Username: {sftp_config['username']}")
    print(f"📁 Remote Directory: {sftp_config['remote_directory']}")
    print()
    
    try:
        # Test SFTP connection
        print("🔄 Attempting SFTP connection...")
        ssh = paramiko.SSHClient()
        ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
        ssh.connect(
            hostname=sftp_config['host'],
            port=sftp_config['port'],
            username=sftp_config['username'],
            password=sftp_config['password']
        )
        print("✅ SSH connection successful!")
        
        print("🔄 Opening SFTP session...")
        sftp = ssh.open_sftp()
        print("✅ SFTP session opened successfully!")
        
        print("🔄 Testing directory access...")
        sftp.chdir(sftp_config['remote_directory'])
        print(f"✅ Successfully accessed directory: {sftp_config['remote_directory']}")
        
        print("🔄 Testing file listing...")
        files = sftp.listdir('.')
        print(f"✅ Directory listing successful! Found {len(files)} items:")
        for file in files[:5]:  # Show first 5 files
            print(f"   - {file}")
        if len(files) > 5:
            print(f"   ... and {len(files) - 5} more files")
        
        print("🔄 Testing file upload...")
        test_content = "This is a test file from Grid India API Data Fetcher"
        test_filename = "test_sftp_connection.txt"
        
        # Create local test file
        with open(test_filename, 'w') as f:
            f.write(test_content)
        
        # Upload test file
        sftp.put(test_filename, test_filename)
        print(f"✅ Test file uploaded successfully: {test_filename}")
        
        # Clean up test file
        try:
            sftp.remove(test_filename)
            print(f"✅ Test file cleaned up: {test_filename}")
        except:
            print(f"⚠️  Could not clean up test file: {test_filename}")
        
        # Clean up local file
        os.remove(test_filename)
        
        sftp.close()
        ssh.close()
        print()
        print("🎉 SFTP connection test completed successfully!")
        print("✅ Your SFTP server is ready for the application!")
        return True
        
    except Exception as e:
        print(f"❌ SFTP connection failed: {e}")
        print()
        print("🔧 Troubleshooting tips:")
        print("   1. Check if the SFTP server is running")
        print("   2. Verify the host and port are correct")
        print("   3. Check if your IP is whitelisted")
        print("   4. Verify username and password")
        print("   5. Check firewall settings")
        print("   6. Ensure paramiko is installed: pip install paramiko")
        return False

def test_api_connection():
    """Test Grid India API connection."""
    print("🔍 Testing Grid India API connection...")
    print()
    
    try:
        from main_sftp import APIDataFetcher
        
        app = APIDataFetcher()
        data = app.fetch_api_data()
        
        if data is not None:
            print("✅ Grid India API connection successful!")
            print(f"📊 Response type: {type(data)}")
            if isinstance(data, dict):
                print(f"📋 Response keys: {list(data.keys())}")
            return True
        else:
            print("❌ Grid India API connection failed")
            return False
            
    except Exception as e:
        print(f"❌ API connection error: {e}")
        return False

def main():
    """Main test function."""
    print("=" * 60)
    print("Grid India API Data Fetcher - SFTP Connection Test")
    print("=" * 60)
    print()
    
    # Test API connection
    api_success = test_api_connection()
    print()
    
    # Test SFTP connection
    sftp_success = test_sftp_connection()
    print()
    
    # Summary
    print("=" * 60)
    print("Test Summary")
    print("=" * 60)
    print(f"Grid India API: {'✅ PASS' if api_success else '❌ FAIL'}")
    print(f"SFTP Server: {'✅ PASS' if sftp_success else '❌ FAIL'}")
    print()
    
    if api_success and sftp_success:
        print("🎉 All tests passed! Your application is ready to run!")
        print()
        print("To start the application:")
        print("  python main_sftp.py start")
        print()
        print("To run once for testing:")
        print("  python main_sftp.py once")
    else:
        print("⚠️  Some tests failed. Please check the issues above.")
        print()
        print("To retry the tests:")
        print("  python test_sftp_connection.py")
        sys.exit(1)

if __name__ == "__main__":
    main()
