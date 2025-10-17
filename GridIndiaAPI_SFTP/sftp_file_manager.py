#!/usr/bin/env python3
"""
SFTP File Manager for Grid India Data
Handles SFTP operations instead of FTP.
"""

import json
import os
import sys
from datetime import datetime
from typing import Dict, Any, Optional
import paramiko

class SFTPFileManager:
    def __init__(self, config_file: str = "config.json"):
        """Initialize SFTP file manager with configuration."""
        self.config = self.load_config(config_file)
        self.sftp = None
        self.ssh = None
    
    def load_config(self, config_file: str) -> Dict[str, Any]:
        """Load configuration from JSON file."""
        try:
            with open(config_file, 'r') as f:
                return json.load(f)
        except FileNotFoundError:
            print(f"❌ Configuration file {config_file} not found.")
            print("Run setup first: python setup_with_ftp.py")
            sys.exit(1)
        except json.JSONDecodeError as e:
            print(f"❌ Error parsing configuration file: {e}")
            sys.exit(1)
    
    def connect_sftp(self) -> bool:
        """Connect to SFTP server."""
        try:
            self.ssh = paramiko.SSHClient()
            self.ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
            
            self.ssh.connect(
                hostname=self.config['ftp']['host'],
                port=self.config['ftp']['port'],
                username=self.config['ftp']['username'],
                password=self.config['ftp']['password']
            )
            
            self.sftp = self.ssh.open_sftp()
            print("✅ Connected to SFTP server")
            return True
            
        except Exception as e:
            print(f"❌ SFTP connection failed: {e}")
            return False
    
    def disconnect_sftp(self):
        """Disconnect from SFTP server."""
        if self.sftp:
            self.sftp.close()
        if self.ssh:
            self.ssh.close()
        self.sftp = None
        self.ssh = None
    
    def list_files(self, pattern: str = None) -> list:
        """List files on SFTP server."""
        if not self.connect_sftp():
            return []
        
        try:
            files = self.sftp.listdir(self.config['ftp']['remote_directory'])
            
            file_list = []
            for filename in files:
                if pattern is None or pattern in filename:
                    try:
                        stat = self.sftp.stat(f"{self.config['ftp']['remote_directory']}/{filename}")
                        file_list.append({
                            'filename': filename,
                            'size': stat.st_size,
                            'modified': datetime.fromtimestamp(stat.st_mtime).strftime('%Y-%m-%d %H:%M:%S')
                        })
                    except:
                        file_list.append({
                            'filename': filename,
                            'size': 'unknown',
                            'modified': 'unknown'
                        })
            
            self.disconnect_sftp()
            return file_list
            
        except Exception as e:
            print(f"❌ Error listing files: {e}")
            self.disconnect_sftp()
            return []
    
    def upload_file(self, local_path: str, remote_path: str = None) -> bool:
        """Upload file to SFTP server."""
        if not self.connect_sftp():
            return False
        
        try:
            if remote_path is None:
                remote_path = f"{self.config['ftp']['remote_directory']}/{os.path.basename(local_path)}"
            
            self.sftp.put(local_path, remote_path)
            print(f"✅ Uploaded {local_path} to {remote_path}")
            self.disconnect_sftp()
            return True
            
        except Exception as e:
            print(f"❌ Error uploading file: {e}")
            self.disconnect_sftp()
            return False
    
    def download_file(self, remote_path: str, local_path: str = None) -> bool:
        """Download file from SFTP server."""
        if not self.connect_sftp():
            return False
        
        try:
            if local_path is None:
                local_path = f"downloaded_{os.path.basename(remote_path)}"
            
            self.sftp.get(remote_path, local_path)
            print(f"✅ Downloaded {remote_path} to {local_path}")
            self.disconnect_sftp()
            return True
            
        except Exception as e:
            print(f"❌ Error downloading file: {e}")
            self.disconnect_sftp()
            return False
    
    def find_latest_data_file(self) -> Optional[str]:
        """Find latest Grid India data file."""
        files = self.list_files("grid_india_data_")
        if not files:
            print("❌ No Grid India data files found")
            return None
        
        # Sort by filename (which includes timestamp)
        files.sort(key=lambda x: x['filename'], reverse=True)
        latest_file = files[0]['filename']
        
        print(f"✅ Latest data file: {latest_file}")
        return latest_file
    
    def find_latest_manifest(self) -> Optional[Dict[str, Any]]:
        """Find and parse latest manifest file."""
        files = self.list_files("latest_file_manifest_")
        if not files:
            print("❌ No manifest files found")
            return None
        
        # Sort by filename (which includes timestamp)
        files.sort(key=lambda x: x['filename'], reverse=True)
        latest_manifest = files[0]['filename']
        
        print(f"✅ Latest manifest: {latest_manifest}")
        
        # Download and parse manifest
        if self.download_file(f"{self.config['ftp']['remote_directory']}/{latest_manifest}", "temp_manifest.json"):
            try:
                with open("temp_manifest.json", 'r') as f:
                    manifest_data = json.load(f)
                os.remove("temp_manifest.json")  # Clean up
                return manifest_data
            except Exception as e:
                print(f"❌ Error parsing manifest: {e}")
                return None
        
        return None

def main():
    """Main function for command-line interface."""
    if len(sys.argv) < 2:
        print("SFTP File Manager for Grid India Data")
        print("Usage: python sftp_file_manager.py [command]")
        print("\nCommands:")
        print("  list                    - List all files on SFTP")
        print("  latest                  - Find latest data file")
        print("  manifest                - Show latest manifest info")
        print("  upload <file>           - Upload specific file")
        print("  download <file>         - Download specific file")
        return
    
    manager = SFTPFileManager()
    command = sys.argv[1].lower()
    
    if command == "list":
        print("📋 Listing files on SFTP server...")
        files = manager.list_files()
        if files:
            print(f"\nFound {len(files)} files:")
            for file_info in files:
                print(f"  {file_info['filename']} ({file_info['size']} bytes, {file_info['modified']})")
        else:
            print("❌ No files found or connection failed")
    
    elif command == "latest":
        print("🔍 Finding latest data file...")
        latest = manager.find_latest_data_file()
        if latest:
            print(f"✅ Latest file: {latest}")
        else:
            print("❌ No latest file found")
    
    elif command == "manifest":
        print("🔍 Finding latest manifest...")
        manifest = manager.find_latest_manifest()
        if manifest:
            print("📋 Latest manifest info:")
            print(json.dumps(manifest, indent=2))
        else:
            print("❌ No manifest found")
    
    elif command == "upload":
        if len(sys.argv) < 3:
            print("❌ Please specify file to upload: python sftp_file_manager.py upload <filename>")
            return
        filename = sys.argv[2]
        print(f"📤 Uploading {filename}...")
        if manager.upload_file(filename):
            print(f"✅ Successfully uploaded {filename}")
        else:
            print(f"❌ Failed to upload {filename}")
    
    elif command == "download":
        if len(sys.argv) < 3:
            print("❌ Please specify file to download: python sftp_file_manager.py download <filename>")
            return
        filename = sys.argv[2]
        print(f"📥 Downloading {filename}...")
        if manager.download_file(f"{manager.config['ftp']['remote_directory']}/{filename}"):
            print(f"✅ Successfully downloaded {filename}")
        else:
            print(f"❌ Failed to download {filename}")
    
    else:
        print(f"❌ Unknown command: {command}")

if __name__ == "__main__":
    main()
