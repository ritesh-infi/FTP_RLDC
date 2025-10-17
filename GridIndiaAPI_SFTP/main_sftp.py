#!/usr/bin/env python3
"""
API Data Fetcher and SFTP Uploader
Automatically fetches data from a whitelisted API, converts to JSON, and uploads to SFTP server.
"""

import json
import time
import logging
import schedule
import requests
import paramiko
from datetime import datetime
import os
import sys
from typing import Dict, Any, Optional
import threading
import signal

class APIDataFetcher:
    def __init__(self, config_file: str = "config.json"):
        """Initialize the API data fetcher with configuration."""
        self.config = self.load_config(config_file)
        self.setup_logging()
        self.running = False
        
    def load_config(self, config_file: str) -> Dict[str, Any]:
        """Load configuration from JSON file."""
        try:
            with open(config_file, 'r') as f:
                config = json.load(f)
            return config
        except FileNotFoundError:
            print(f"Configuration file {config_file} not found. Creating default config...")
            self.create_default_config(config_file)
            return self.load_config(config_file)
        except json.JSONDecodeError as e:
            print(f"Error parsing configuration file: {e}")
            sys.exit(1)
    
    def create_default_config(self, config_file: str):
        """Create a default configuration file."""
        default_config = {
            "api": {
                "url": "https://gateway.grid-india.in/POSOCO/reports/1.0/WebAccessAPI/GetUtilityExternalSharedData?apikey=b8476349-b84a-40fd-bda6-e223d5cb0125",
                "method": "POST",
                "headers": {
                    "Content-Type": "application/json",
                    "Authorization": "Basic dXNyX1BPTkRJQ0hFUlJZOldiZXNJbnRlQDE3MTI1MA=="
                },
                "request_data": {
                    "Date": "13-10-2025",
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
                "enabled": True
            },
            "logging": {
                "level": "INFO",
                "file": "grid_india_fetcher.log"
            }
        }
        
        with open(config_file, 'w') as f:
            json.dump(default_config, f, indent=4)
        print(f"Default configuration created at {config_file}. Please update it with your settings.")
    
    def setup_logging(self):
        """Setup logging configuration."""
        log_level = getattr(logging, self.config['logging']['level'].upper())
        logging.basicConfig(
            level=log_level,
            format='%(asctime)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler(self.config['logging']['file']),
                logging.StreamHandler()
            ]
        )
        self.logger = logging.getLogger(__name__)
    
    def fetch_api_data(self) -> Optional[Dict[str, Any]]:
        """Fetch data from the API endpoint."""
        try:
            self.logger.info(f"Fetching data from API: {self.config['api']['url']}")
            
            # Prepare request data
            request_data = self.config['api'].get('request_data', {})
            
            # Use POST method for this API
            method = self.config['api'].get('method', 'POST')
            
            if method.upper() == 'POST':
                response = requests.post(
                    self.config['api']['url'],
                    headers=self.config['api']['headers'],
                    json=request_data,
                    timeout=self.config['api']['timeout']
                )
            else:
                response = requests.get(
                    self.config['api']['url'],
                    headers=self.config['api']['headers'],
                    timeout=self.config['api']['timeout']
                )
            
            response.raise_for_status()
            
            # Try to parse as JSON
            try:
                data = response.json()
                self.logger.info("Successfully fetched and parsed JSON data")
                return data
            except json.JSONDecodeError:
                # If not JSON, return as text
                self.logger.info("API returned non-JSON data, storing as text")
                return {"raw_data": response.text, "content_type": response.headers.get('content-type', 'unknown')}
                
        except requests.exceptions.RequestException as e:
            self.logger.error(f"Error fetching data from API: {e}")
            return None
        except Exception as e:
            self.logger.error(f"Unexpected error during API fetch: {e}")
            return None
    
    def save_json_to_file(self, data: Dict[str, Any]) -> str:
        """Save data to a JSON file with timestamp."""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"grid_india_data_{timestamp}.json"
        
        # Add comprehensive metadata
        json_data = {
            "timestamp": datetime.now().isoformat(),
            "date": datetime.now().strftime("%Y-%m-%d"),
            "time": datetime.now().strftime("%H:%M:%S"),
            "filename": filename,
            "api_source": "Grid India POSOCO",
            "data": data
        }
        
        try:
            with open(filename, 'w') as f:
                json.dump(json_data, f, indent=2)
            
            self.logger.info(f"Data saved to {filename}")
            return filename
        except Exception as e:
            self.logger.error(f"Error saving JSON file: {e}")
            return None
    
    def upload_to_sftp(self, filename: str) -> bool:
        """Upload file to SFTP server with manifest."""
        try:
            self.logger.info(f"Uploading {filename} to SFTP server")
            
            # Connect to SFTP server
            ssh = paramiko.SSHClient()
            ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
            ssh.connect(
                hostname=self.config['ftp']['host'],
                port=self.config['ftp']['port'],
                username=self.config['ftp']['username'],
                password=self.config['ftp']['password']
            )
            
            sftp = ssh.open_sftp()
            
            # Upload main data file
            remote_path = f"{self.config['ftp']['remote_directory']}/{filename}"
            sftp.put(filename, remote_path)
            
            # Create and upload manifest file
            manifest_filename = self.create_manifest_file(filename)
            if manifest_filename:
                manifest_remote_path = f"{self.config['ftp']['remote_directory']}/{manifest_filename}"
                sftp.put(manifest_filename, manifest_remote_path)
                self.cleanup_local_file(manifest_filename)
            
            sftp.close()
            ssh.close()
            
            self.logger.info(f"Successfully uploaded {filename} to SFTP server")
            return True
            
        except Exception as e:
            self.logger.error(f"Error uploading to SFTP: {e}")
            return False
    
    def create_manifest_file(self, data_filename: str) -> str:
        """Create a manifest file with latest file information."""
        try:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            manifest_filename = f"latest_file_manifest_{timestamp}.json"
            
            manifest_data = {
                "latest_file": data_filename,
                "upload_timestamp": datetime.now().isoformat(),
                "upload_date": datetime.now().strftime("%Y-%m-%d"),
                "upload_time": datetime.now().strftime("%H:%M:%S"),
                "api_source": "Grid India POSOCO",
                "file_size_bytes": os.path.getsize(data_filename) if os.path.exists(data_filename) else 0,
                "status": "uploaded"
            }
            
            with open(manifest_filename, 'w') as f:
                json.dump(manifest_data, f, indent=2)
            
            self.logger.info(f"Created manifest file: {manifest_filename}")
            return manifest_filename
            
        except Exception as e:
            self.logger.error(f"Error creating manifest file: {e}")
            return None
    
    def cleanup_local_file(self, filename: str):
        """Remove local file after successful upload."""
        try:
            os.remove(filename)
            self.logger.info(f"Cleaned up local file: {filename}")
        except Exception as e:
            self.logger.error(f"Error cleaning up file {filename}: {e}")
    
    def process_data(self):
        """Main process: fetch data, save to JSON, upload to SFTP."""
        self.logger.info("Starting data processing cycle")
        
        # Fetch data from API
        data = self.fetch_api_data()
        if data is None:
            self.logger.warning("No data fetched from API, skipping this cycle")
            return
        
        # Save to JSON file
        filename = self.save_json_to_file(data)
        if filename is None:
            self.logger.error("Failed to save data to JSON file")
            return
        
        # Upload to SFTP
        if self.upload_to_sftp(filename):
            self.cleanup_local_file(filename)
            self.logger.info("Data processing cycle completed successfully")
        else:
            self.logger.error("Failed to upload to SFTP, keeping local file")
    
    def update_schedule_interval(self, minutes: int):
        """Dynamically update the schedule interval."""
        self.logger.info(f"Updating schedule interval to {minutes} minutes")
        schedule.clear()
        schedule.every(minutes).minutes.do(self.process_data)
        self.config['schedule']['interval_minutes'] = minutes
        self.save_config()
    
    def save_config(self):
        """Save current configuration to file."""
        try:
            with open("config.json", 'w') as f:
                json.dump(self.config, f, indent=4)
        except Exception as e:
            self.logger.error(f"Error saving configuration: {e}")
    
    def start_scheduler(self):
        """Start the scheduled data processing."""
        if not self.config['schedule']['enabled']:
            self.logger.info("Scheduling is disabled in configuration")
            return
        
        interval = self.config['schedule']['interval_minutes']
        schedule.every(interval).minutes.do(self.process_data)
        
        self.logger.info(f"Starting scheduler with {interval} minute intervals")
        self.running = True
        
        # Run initial fetch
        self.process_data()
        
        # Keep running
        while self.running:
            schedule.run_pending()
            time.sleep(1)
    
    def stop_scheduler(self):
        """Stop the scheduler."""
        self.logger.info("Stopping scheduler")
        self.running = False
    
    def run_once(self):
        """Run the data processing once (for testing)."""
        self.logger.info("Running data processing once")
        self.process_data()

def signal_handler(signum, frame):
    """Handle shutdown signals."""
    print("\nReceived shutdown signal. Stopping application...")
    global app
    if app:
        app.stop_scheduler()
    sys.exit(0)

if __name__ == "__main__":
    # Setup signal handlers
    signal.signal(signal.SIGINT, signal_handler)
    signal.signal(signal.SIGTERM, signal_handler)
    
    app = APIDataFetcher()
    
    # Check command line arguments
    if len(sys.argv) > 1:
        if sys.argv[1] == "once":
            app.run_once()
        elif sys.argv[1] == "start":
            app.start_scheduler()
        else:
            print("Usage: python main_sftp.py [once|start]")
            print("  once  - Run data processing once")
            print("  start - Start continuous scheduling (default)")
    else:
        app.start_scheduler()
